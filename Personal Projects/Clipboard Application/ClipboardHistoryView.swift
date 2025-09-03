import SwiftUI
import Cocoa

struct ClipboardHistoryView: View {
    @ObservedObject var clipboardManager: ClipboardManager
    @State private var searchText = ""
    @State private var selectedIndex: Int? = nil
    
    private var filteredItems: [ClipboardItem] {
        if searchText.isEmpty {
            return clipboardManager.clipboardItems
        } else {
            return clipboardManager.clipboardItems.filter { item in
                item.preview.localizedCaseInsensitiveContains(searchText)
            }
        }
    }
    
    var body: some View {
        VStack(spacing: 0) {
            headerView
            
            if filteredItems.isEmpty {
                emptyStateView
            } else {
                itemsList
            }
        }
        .frame(width: 400, height: 500)
        .background(Color(NSColor.windowBackgroundColor))
        .onReceive(NotificationCenter.default.publisher(for: NSApplication.didBecomeActiveNotification)) {_ in
            refreshData()
        }
    }
    
    private var headerView: some View {
        VStack(spacing: 8) {
            HStack {
                Text("Clipboard History")
                    .font(.headline)
                    .foregroundColor(.primary)
                
                Spacer()
                
                Button("Clear") {
                    clipboardManager.clearHistory()
                }
                .buttonStyle(.borderless)
                .foregroundColor(.red)
            }
            .padding(.horizontal, 16)
            .padding(.top, 12)
            
            SearchBar(text: $searchText)
                .padding(.horizontal, 16)
        }
        .padding(.bottom, 8)
        .background(Color(NSColor.controlBackgroundColor))
    }
    
    private var emptyStateView: some View {
        VStack {
            Image(systemName: "doc.on.clipboard")
                .font(.system(size: 48))
                .foregroundColor(.secondary)
            
            Text(searchText.isEmpty ? "No clipboard history yet" : "No items match your search")
                .font(.title2)
                .foregroundColor(.secondary)
            
            if searchText.isEmpty {
                Text("Copy something to get started")
                    .font(.body)
                    .foregroundColor(.secondary)
            }
        }
        .frame(maxWidth: .infinity, maxHeight: .infinity)
    }
    
    private var itemsList: some View {
        ScrollView {
            LazyVStack(spacing: 1) {
                ForEach(Array(filteredItems.enumerated()), id: \.element.id) { index, item in
                    ClipboardItemRow(
                        item: item,
                        isSelected: selectedIndex == index,
                        onSelect: {
                            selectItem(at: index)
                        },
                        onCopy: {
                            copyItem(item)
                        },
                        onDelete: {
                            clipboardManager.removeItem(item)
                        }
                    )
                    .onTapGesture {
                        copyItem(item)
                    }
                }
            }
        }
        .background(Color(NSColor.textBackgroundColor))
        .onAppear {
            if !filteredItems.isEmpty {
                selectedIndex = 0
            }
        }
    }
    
    private func selectItem(at index: Int) {
        selectedIndex = index
    }
    
    private func copyItem(_ item: ClipboardItem) {
        clipboardManager.copyToClipboard(item)
        closePopover()
    }
    
    private func closePopover() {
        if let appDelegate = NSApp.delegate as? AppDelegate {
            appDelegate.popover.performClose(nil)
        }
    }
    
    func refreshData() {
        
    }
}

struct SearchBar: View {
    @Binding var text: String
    
    var body: some View {
        HStack {
            Image(systemName: "magnifyingglass")
                .foregroundColor(.secondary)
            
            TextField("Search clipboard history...", text: $text)
                .textFieldStyle(.plain)
        }
        .padding(8)
        .background(Color(NSColor.textBackgroundColor))
        .cornerRadius(6)
    }
}

struct ClipboardItemRow: View {
    let item: ClipboardItem
    let isSelected: Bool
    let onSelect: () -> Void
    let onCopy: () -> Void
    let onDelete: () -> Void
    
    @State private var isHovered = false
    
    var body: some View {
        HStack(spacing: 12) {
            contentIcon
            
            VStack(alignment: .leading, spacing: 4) {
                contentPreview
                timestampView
            }
            
            Spacer()
            
            if isHovered {
                actionButtons
            }
        }
        .padding(.horizontal, 16)
        .padding(.vertical, 12)
        .background(backgroundColor)
        .onHover { hovering in
            isHovered = hovering
        }
        .onTapGesture {
            onSelect()
        }
    }
    
    private var contentIcon: some View {
        Group {
            switch item.content {
            case .text:
                Image(systemName: "doc.text")
            case .image:
                Image(systemName: "photo")
            case .file:
                Image(systemName: "doc")
            }
        }
        .font(.title2)
        .foregroundColor(.secondary)
        .frame(width: 24)
    }
    
    private var contentPreview: some View {
        Text(item.preview)
            .font(.body)
            .lineLimit(2)
            .foregroundColor(.primary)
            .frame(maxWidth: .infinity, alignment: .leading)
    }
    
    private var timestampView: some View {
        Text(formatTimestamp(item.timestamp))
            .font(.caption)
            .foregroundColor(.secondary)
    }
    
    private var actionButtons: some View {
        HStack(spacing: 8) {
            Button(action: onCopy) {
                Image(systemName: "doc.on.doc")
                    .font(.caption)
            }
            .buttonStyle(.borderless)
            .help("Copy to clipboard")
            
            Button(action: onDelete) {
                Image(systemName: "trash")
                    .font(.caption)
            }
            .buttonStyle(.borderless)
            .foregroundColor(.red)
            .help("Delete item")
        }
    }
    
    private var backgroundColor: Color {
        if isSelected {
            return Color.accentColor.opacity(0.1)
        } else if isHovered {
            return Color(NSColor.controlAccentColor).opacity(0.05)
        } else {
            return Color.clear
        }
    }
    
    private func formatTimestamp(_ date: Date) -> String {
        let formatter = RelativeDateTimeFormatter()
        formatter.unitsStyle = .short
        return formatter.localizedString(for: date, relativeTo: Date())
    }
}