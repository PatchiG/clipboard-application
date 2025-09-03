import SwiftUI
import Cocoa

@main
struct ClipboardApp: App {
    @NSApplicationDelegateAdaptor(AppDelegate.self) var appDelegate
    
    var body: some Scene {
        Settings {
            EmptyView()
        }
    }
}

class AppDelegate: NSObject, NSApplicationDelegate {
    var statusItem: NSStatusItem!
    var clipboardManager: ClipboardManager!
    var hotKeyManager: HotKeyManager!
    var popover: NSPopover!
    var clipboardHistoryView: ClipboardHistoryView!
    
    func applicationDidFinishLaunching(_ notification: Notification) {
        NSApp.setActivationPolicy(.accessory)
        
        setupStatusItem()
        setupClipboardManager()
        setupHotKeyManager()
        setupPopover()
        
        print("Clipboard Application started successfully")
    }
    
    private func setupStatusItem() {
        statusItem = NSStatusBar.system.statusItem(withLength: NSStatusItem.squareLength)
        
        if let button = statusItem.button {
            button.image = NSImage(systemSymbolName: "doc.on.clipboard", accessibilityDescription: "Clipboard")
            button.action = #selector(statusItemClicked)
            button.target = self
        }
    }
    
    private func setupClipboardManager() {
        clipboardManager = ClipboardManager()
        clipboardManager.delegate = self
        clipboardManager.startMonitoring()
    }
    
    private func setupHotKeyManager() {
        hotKeyManager = HotKeyManager()
        hotKeyManager.delegate = self
        hotKeyManager.registerHotKey()
    }
    
    private func setupPopover() {
        popover = NSPopover()
        clipboardHistoryView = ClipboardHistoryView(clipboardManager: clipboardManager)
        popover.contentViewController = NSHostingController(rootView: clipboardHistoryView)
        popover.behavior = .transient
    }
    
    @objc func statusItemClicked() {
        showClipboardHistory()
    }
    
    func showClipboardHistory() {
        if let button = statusItem.button {
            if popover.isShown {
                popover.performClose(nil)
            } else {
                popover.show(relativeTo: button.bounds, of: button, preferredEdge: .minY)
                popover.contentViewController?.view.window?.makeKey()
            }
        }
    }
    
    func applicationWillTerminate(_ notification: Notification) {
        hotKeyManager.unregisterHotKey()
        clipboardManager.stopMonitoring()
    }
}

extension AppDelegate: ClipboardManagerDelegate {
    func clipboardDidChange() {
        clipboardHistoryView.refreshData()
    }
}

extension AppDelegate: HotKeyManagerDelegate {
    func hotKeyPressed() {
        showClipboardHistory()
    }
}