export const metadata = {
  title: 'RAG Q&A Chatbot',
  description: 'Question answering chatbot using RAG',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
