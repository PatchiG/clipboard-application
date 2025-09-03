# Clipboard Application for macOS

A powerful clipboard manager for macOS that stores your copy history and allows quick access via global hotkeys.

## Features

- **Automatic Clipboard Monitoring**: Automatically captures anything you copy (Command+C)
- **Global Hotkey Access**: Press Option+V to open clipboard history
- **Multiple Content Types**: Supports text, images, and files
- **Persistent Storage**: Text clipboard history persists between app launches
- **Search Functionality**: Quickly find items in your clipboard history
- **Menu Bar Integration**: Lives in your menu bar for easy access
- **Clean Interface**: Modern SwiftUI-based interface

## Requirements

- macOS 14.0 or later
- Xcode 15.0 or later (for building)

## Installation

1. Open the project in Xcode:
   ```bash
   open ClipboardApp.xcodeproj
   ```

2. Build and run the project (Command+R)

3. Grant necessary permissions when prompted:
   - Accessibility permissions (for global hotkeys)
   - Screen Recording permissions (may be required for some clipboard content)

## Usage

1. **Automatic Clipboard Capture**: Just copy anything as usual (Command+C)
2. **View History**: Press Option+V or click the clipboard icon in the menu bar
3. **Paste from History**: Click on any item in the history to copy it back to clipboard
4. **Search**: Use the search bar to find specific items
5. **Delete Items**: Hover over items and click the trash icon to remove them
6. **Clear History**: Click "Clear" button to remove all items

## Architecture

The application consists of several key components:

- **ClipboardApp.swift**: Main application entry point and coordinator
- **ClipboardManager.swift**: Handles clipboard monitoring and data management
- **HotKeyManager.swift**: Manages global hotkey registration (Option+V)
- **ClipboardHistoryView.swift**: SwiftUI interface for displaying clipboard history
- **ClipboardItem.swift**: Data model for clipboard items

## Privacy

This application:
- Stores clipboard data locally on your device
- Does not send any data to external servers
- Only text items are persisted between app launches
- Respects system clipboard privacy settings

## Building from Source

1. Clone or download this repository
2. Open `ClipboardApp.xcodeproj` in Xcode
3. Select your development team in project settings
4. Build and run the project

## Customization

You can modify:
- Maximum number of stored items (change `maxItems` in ClipboardManager)
- Clipboard polling interval (change timer interval in `startMonitoring`)
- Hotkey combination (modify HotKeyManager)
- UI appearance and layout (modify ClipboardHistoryView)

## Troubleshooting

- If hotkeys don't work, check System Preferences > Security & Privacy > Accessibility
- If the app doesn't capture clipboard changes, restart the application
- For build issues, ensure you're using Xcode 15.0 or later with macOS 14.0+ deployment target

## License

This project is open source and available under the MIT License.