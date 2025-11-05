import SwiftUI

struct ContentView: View {
    @StateObject private var feedService: FeedService = FeedService()

    var body: some View {
        TabView {
            FeedView()
                .tabItem {
                    Label("Feed", systemImage: "house")
                }

            ComposeView()
                .tabItem {
                    Label("Compose", systemImage: "square.and.pencil")
                }

            ProfileView()
                .tabItem {
                    Label("Profile", systemImage: "person")
                }
        }
        .environmentObject(feedService)
    }
}

#Preview {
    ContentView()
}
