export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body style={{ fontFamily: 'Arial, sans-serif', margin: 0, background: '#f6f7f9' }}>
        <nav style={{ padding: '16px 24px', background: '#0f172a', color: '#fff', display: 'flex', gap: 16 }}>
          <a href="/" style={{ color: '#fff' }}>Home</a>
          <a href="/estimator" style={{ color: '#fff' }}>Estimator</a>
          <a href="/estimator/history" style={{ color: '#fff' }}>History</a>
          <a href="/estimator/compare" style={{ color: '#fff' }}>Compare</a>
          <a href="/market-analysis" style={{ color: '#fff' }}>Market Analysis</a>
        </nav>
        <main style={{ padding: 24 }}>{children}</main>
      </body>
    </html>
  )
}
