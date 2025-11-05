import Foundation

struct Post: Identifiable, Hashable {
    let id: UUID
    let authorName: String
    let contentText: String
    let createdAt: Date
    var likeCount: Int

    init(id: UUID = UUID(), authorName: String, contentText: String, createdAt: Date = Date(), likeCount: Int = 0) {
        self.id = id
        self.authorName = authorName
        self.contentText = contentText
        self.createdAt = createdAt
        self.likeCount = likeCount
    }
}

extension Post {
    static let mock: [Post] = [
        Post(authorName: "Nefertari", contentText: "Sunrise over the Nile feels magical today. ☀️", createdAt: Date().addingTimeInterval(-60 * 10), likeCount: 12),
        Post(authorName: "Imhotep", contentText: "Iterating on a new pyramid design. Geometry is art.", createdAt: Date().addingTimeInterval(-60 * 60 * 2), likeCount: 34),
        Post(authorName: "Cleopatra", contentText: "Strategy meeting went well. Onward.", createdAt: Date().addingTimeInterval(-60 * 60 * 24), likeCount: 89)
    ]
}


