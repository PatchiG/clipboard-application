import Foundation
import Cocoa

protocol ClipboardManagerDelegate: AnyObject {
    func clipboardDidChange()
}

class ClipboardManager: ObservableObject {
    weak var delegate: ClipboardManagerDelegate?
    private var timer: Timer?
    private var lastChangeCount: Int = 0
    
    @Published var clipboardItems: [ClipboardItem] = []
    private let maxItems = 100
    
    init() {
        lastChangeCount = NSPasteboard.general.changeCount
        loadClipboardHistory()
    }
    
    func startMonitoring() {
        timer = Timer.scheduledTimer(withTimeInterval: 0.5, repeats: true) { [weak self] _ in
            self?.checkClipboard()
        }
    }
    
    func stopMonitoring() {
        timer?.invalidate()
        timer = nil
    }
    
    private func checkClipboard() {
        let pasteboard = NSPasteboard.general
        
        if pasteboard.changeCount != lastChangeCount {
            lastChangeCount = pasteboard.changeCount
            processClipboardChange()
        }
    }
    
    private func processClipboardChange() {
        let pasteboard = NSPasteboard.general
        
        if let string = pasteboard.string(forType: .string) {
            addTextItem(string)
        } else if let image = pasteboard.readObjects(forClasses: [NSImage.self])?.first as? NSImage {
            addImageItem(image)
        } else if let fileURLs = pasteboard.readObjects(forClasses: [NSURL.self]) as? [URL] {
            addFileItems(fileURLs)
        }
        
        delegate?.clipboardDidChange()
    }
    
    private func addTextItem(_ text: String) {
        let trimmedText = text.trimmingCharacters(in: .whitespacesAndNewlines)
        
        if !trimmedText.isEmpty && !isDuplicate(text: trimmedText) {
            let item = ClipboardItem(
                id: UUID(),
                content: .text(trimmedText),
                timestamp: Date(),
                preview: String(trimmedText.prefix(100))
            )
            
            DispatchQueue.main.async {
                self.clipboardItems.insert(item, at: 0)
                self.limitItems()
                self.saveClipboardHistory()
            }
        }
    }
    
    private func addImageItem(_ image: NSImage) {
        let item = ClipboardItem(
            id: UUID(),
            content: .image(image),
            timestamp: Date(),
            preview: "Image (\(Int(image.size.width))x\(Int(image.size.height)))"
        )
        
        DispatchQueue.main.async {
            self.clipboardItems.insert(item, at: 0)
            self.limitItems()
            self.saveClipboardHistory()
        }
    }
    
    private func addFileItems(_ urls: [URL]) {
        for url in urls {
            let item = ClipboardItem(
                id: UUID(),
                content: .file(url),
                timestamp: Date(),
                preview: url.lastPathComponent
            )
            
            DispatchQueue.main.async {
                self.clipboardItems.insert(item, at: 0)
            }
        }
        
        DispatchQueue.main.async {
            self.limitItems()
            self.saveClipboardHistory()
        }
    }
    
    private func isDuplicate(text: String) -> Bool {
        return clipboardItems.first { item in
            if case .text(let existingText) = item.content {
                return existingText == text
            }
            return false
        } != nil
    }
    
    private func limitItems() {
        if clipboardItems.count > maxItems {
            clipboardItems.removeLast(clipboardItems.count - maxItems)
        }
    }
    
    func copyToClipboard(_ item: ClipboardItem) {
        let pasteboard = NSPasteboard.general
        pasteboard.clearContents()
        
        switch item.content {
        case .text(let text):
            pasteboard.setString(text, forType: .string)
        case .image(let image):
            pasteboard.writeObjects([image])
        case .file(let url):
            pasteboard.writeObjects([url as NSURL])
        }
        
        lastChangeCount = pasteboard.changeCount
    }
    
    func removeItem(_ item: ClipboardItem) {
        DispatchQueue.main.async {
            self.clipboardItems.removeAll { $0.id == item.id }
            self.saveClipboardHistory()
        }
    }
    
    func clearHistory() {
        DispatchQueue.main.async {
            self.clipboardItems.removeAll()
            self.saveClipboardHistory()
        }
    }
    
    private func saveClipboardHistory() {
        let encoder = JSONEncoder()
        let textItems = clipboardItems.compactMap { item -> ClipboardItemData? in
            switch item.content {
            case .text(let text):
                return ClipboardItemData(id: item.id, text: text, timestamp: item.timestamp, preview: item.preview)
            default:
                return nil
            }
        }
        
        if let data = try? encoder.encode(textItems) {
            UserDefaults.standard.set(data, forKey: "ClipboardHistory")
        }
    }
    
    private func loadClipboardHistory() {
        guard let data = UserDefaults.standard.data(forKey: "ClipboardHistory"),
              let savedItems = try? JSONDecoder().decode([ClipboardItemData].self, from: data) else {
            return
        }
        
        clipboardItems = savedItems.map { itemData in
            ClipboardItem(
                id: itemData.id,
                content: .text(itemData.text),
                timestamp: itemData.timestamp,
                preview: itemData.preview
            )
        }
    }
}

struct ClipboardItemData: Codable {
    let id: UUID
    let text: String
    let timestamp: Date
    let preview: String
}