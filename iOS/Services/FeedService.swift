import Foundation
import Combine

final class FeedService: ObservableObject {
    @Published private(set) var posts: [Post] = []

    func loadInitial() {
        posts = Post.mock
    }

    func refresh() async {
        try? await Task.sleep(nanoseconds: 400_000_000)
        await MainActor.run {
            self.posts = Post.mock.shuffled()
        }
    }

    func addPost(authorName: String, contentText: String) {
        let newPost = Post(authorName: authorName, contentText: contentText)
        posts.insert(newPost, at: 0)
    }

    func toggleLike(for postId: UUID) {
        guard let index = posts.firstIndex(where: { $0.id == postId }) else { return }
        var updated = posts[index]
        updated.likeCount += 1
        posts[index] = updated
    }
}


