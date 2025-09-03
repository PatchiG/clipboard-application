import Foundation
import Carbon
import Cocoa

protocol HotKeyManagerDelegate: AnyObject {
    func hotKeyPressed()
}

class HotKeyManager {
    weak var delegate: HotKeyManagerDelegate?
    private var hotKeyRef: EventHotKeyRef?
    private let hotKeyID = EventHotKeyID(signature: OSType(fourCharCodeFrom: "CLIP"), id: 1)
    
    func registerHotKey() {
        let modifiers = UInt32(optionKey)
        let keyCode = UInt32(kVK_ANSI_V)
        
        var eventType = EventTypeSpec(eventClass: OSType(kEventClassKeyboard),
                                      eventKind: OSType(kEventHotKeyPressed))
        
        InstallEventHandler(GetApplicationEventTarget(),
                           { (handler, event, userData) -> OSStatus in
                               let manager = Unmanaged<HotKeyManager>.fromOpaque(userData!).takeUnretainedValue()
                               manager.delegate?.hotKeyPressed()
                               return noErr
                           },
                           1,
                           &eventType,
                           Unmanaged.passUnretained(self).toOpaque(),
                           nil)
        
        let status = RegisterEventHotKey(keyCode,
                                       modifiers,
                                       hotKeyID,
                                       GetApplicationEventTarget(),
                                       0,
                                       &hotKeyRef)
        
        if status != noErr {
            print("Failed to register hot key: \(status)")
        } else {
            print("Hot key registered successfully (Option+V)")
        }
    }
    
    func unregisterHotKey() {
        if let hotKeyRef = hotKeyRef {
            UnregisterEventHotKey(hotKeyRef)
            self.hotKeyRef = nil
        }
    }
}

private func fourCharCodeFrom(_ string: String) -> FourCharCode {
    assert(string.count == 4)
    var result: FourCharCode = 0
    for char in string.utf8 {
        result = (result << 8) + FourCharCode(char)
    }
    return result
}