type Props = {
  children: React.ReactNode;
};

export default function MainLayout({
  children,
}: Props) {

  return (
    <div
      style={{
        width: "100vw",
        height: "100vh",
        background:
          "radial-gradient(circle at top, #07152f 0%, #020617 55%)",
        overflow: "hidden",
        position: "relative",
      }}
    >

      {/* IGO BRANDING */}

      <div
        style={{
          position: "absolute",
          top: "24px",
          left: "32px",
          zIndex: 20,
          display: "flex",
          flexDirection: "column",
          gap: "6px",
        }}
      >

        <div
          style={{
            fontSize: "54px",
            fontWeight: 800,
            color: "#ffffff",
            letterSpacing: "-2px",
            lineHeight: 1,
          }}
        >
          IGO
        </div>

        <div
          style={{
            fontSize: "14px",
            color: "#94a3b8",
            letterSpacing: "1px",
          }}
        >
          Crane Intelligence Platform
        </div>

      </div>

      {/* VIEWPORT */}

      <main
        style={{
          width: "100%",
          height: "100%",
          padding: "12px",
        }}
      >

        <div
          style={{
            width: "100%",
            height: "100%",
            borderRadius: "28px",
            overflow: "hidden",
            border:
              "1px solid rgba(30, 41, 59, 0.85)",
            background: "#020617",
            boxShadow:
              `
              inset 0 0 120px rgba(15, 23, 42, 0.9),
              0 0 80px rgba(2, 6, 23, 0.95)
              `,
            position: "relative",
          }}
        >

          {/* TOP ATMOSPHERIC GLOW */}

          <div
            style={{
              position: "absolute",
              inset: 0,
              background:
                `
                radial-gradient(
                  circle at top,
                  rgba(37, 99, 235, 0.12),
                  transparent 45%
                )
                `,
              pointerEvents: "none",
              zIndex: 1,
            }}
          />

          {/* CONTENT */}

          <div
            style={{
              width: "100%",
              height: "100%",
              position: "relative",
              zIndex: 2,
            }}
          >
            {children}
          </div>

        </div>

      </main>

    </div>
  );
}