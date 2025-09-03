import Foundation
import Cocoa

struct ClipboardItem: Identifiable, Equatable {
    let id: UUID
    let content: ClipboardContent
    let timestamp: Date
    let preview: String
    
    static func == (lhs: ClipboardItem, rhs: ClipboardItem) -> Bool {
        return lhs.id == rhs.id
    }
}

enum ClipboardContent {
    case text(String)
    case image(NSImage)
    case file(URL)
}

extension ClipboardContent: Equatable {
    static func == (lhs: ClipboardContent, rhs: ClipboardContent) -> Bool {
        switch (lhs, rhs) {
        case (.text(let lhsText), .text(let rhsText)):
            return lhsText == rhsText
        case (.file(let lhsURL), .file(let rhsURL)):
            return lhsURL == rhsURL
        case (.image, .image):
            return true
        default:
            return false
        }
    }
}