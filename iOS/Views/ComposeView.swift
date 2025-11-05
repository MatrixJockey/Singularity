import SwiftUI

struct ComposeView: View {
    @EnvironmentObject private var feedService: FeedService
    @State private var authorName: String = "You"
    @State private var contentText: String = ""

    var isPostDisabled: Bool { contentText.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty }

    var body: some View {
        NavigationStack {
            VStack(spacing: 12) {
                TextField("Name", text: $authorName)
                    .textFieldStyle(.roundedBorder)

                TextEditor(text: $contentText)
                    .frame(minHeight: 160)
                    .overlay(
                        RoundedRectangle(cornerRadius: 8)
                            .stroke(.secondary.opacity(0.2))
                    )

                Spacer()
            }
            .padding()
            .navigationTitle("Compose")
            .toolbar {
                ToolbarItem(placement: .topBarTrailing) {
                    Button("Post") {
                        feedService.addPost(authorName: authorName, contentText: contentText)
                        contentText = ""
                    }
                    .disabled(isPostDisabled)
                }
            }
        }
    }
}

#Preview {
    ComposeView().environmentObject(FeedService())
}


