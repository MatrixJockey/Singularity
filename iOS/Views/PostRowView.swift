import SwiftUI

struct PostRowView: View {
    let post: Post
    let onLike: () -> Void

    var body: some View {
        VStack(alignment: .leading, spacing: 8) {
            HStack {
                Text(post.authorName)
                    .font(.headline)
                Spacer()
                Text(relativeTime(from: post.createdAt))
                    .font(.caption)
                    .foregroundStyle(.secondary)
            }

            Text(post.contentText)
                .font(.body)

            HStack(spacing: 16) {
                Button(action: onLike) {
                    Label("\(post.likeCount)", systemImage: "heart")
                }
                .buttonStyle(.borderless)
                .tint(.pink)

                Spacer()
            }
        }
        .padding(.vertical, 8)
    }

    private func relativeTime(from date: Date) -> String {
        let formatter = RelativeDateTimeFormatter()
        formatter.unitsStyle = .short
        return formatter.localizedString(for: date, relativeTo: Date())
    }
}

#Preview {
    PostRowView(post: Post.mock.first!, onLike: {})
        .padding()
}


