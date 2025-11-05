# iOS SwiftUI Starter (Importable)

This folder contains starter SwiftUI files you can import into a new Xcode iOS app.

## Create the Xcode project
1. Open Xcode → File → New → Project…
2. iOS → App → Next
3. Product Name: "Kemet"
4. Team: your Apple ID team
5. Organization Identifier: e.g. `com.yourcompany`
6. Interface: SwiftUI
7. Language: Swift
8. Include tests: optional → Create

## Add these files
- In Xcode’s Project Navigator, right-click your app target group → "Add Files to \"<YourApp>\"…"
- Select `iOS/MansaApp.swift` and `iOS/ContentView.swift`
- Check "Copy items if needed" → Add

If Xcode generated its own `YourAppApp.swift` and `ContentView.swift`, you can:
- Replace contents with the ones here, or
- Delete the generated files and add these files instead.

## App Icon: Ankh symbol
This repo includes an asset catalog placeholder at `iOS/Assets.xcassets/AppIcon.appiconset/Contents.json`.

Steps:
1. Prepare a square Ankh icon source (1024×1024 PNG preferred, no transparency for final icon). If you have an SVG, export 1024×1024 PNG.
2. In Xcode, select your app target → General → App Icons and Launch Images:
   - Set App Icons Source to the AppIcon in your asset catalog (or create one if Xcode asks).
3. In the Asset Catalog (`Assets.xcassets` → `AppIcon`), drop the generated icon sizes or use Xcode to generate from 1024×1024.

Tips:
- Keep the background consistent (solid color or gradient). Avoid small strokes that disappear at small sizes.
- Ensure the Ankh fits the safe inset; don’t let edges clip.

## Run
- Select an iPhone simulator and press Cmd+R.

## Next steps
- Bundle ID (e.g., `com.yourcompany.kemet`)
- Minimum iOS version (iOS 16+ recommended for `NavigationStack`)
- Navigation and feature screens
- Theming and typography
- Local/remote data sources
- Analytics and crash reporting
- CI with Xcode Cloud or GitHub Actions
