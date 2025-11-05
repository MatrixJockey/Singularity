import SwiftUI

struct FeedView: View {
    @EnvironmentObject private var feedService: FeedService

    var body: some View {
        NavigationStack {
            List(feedService.posts) { post in
                PostRowView(post: post) {
                    feedService.toggleLike(for: post.id)
                }
            }
            .listStyle(.plain)
            .navigationTitle("Feed")
            .task {
                if feedService.posts.isEmpty {
                    feedService.loadInitial()
                }
            }
            .refreshable {
                await feedService.refresh()
            }
        }
    }
}

#Preview {
    FeedView()
        .environmentObject(FeedService())
}


