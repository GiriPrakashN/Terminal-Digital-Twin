const menuItems = [
  "Command Center",
  "Live Cranes",
  "AI Insights",
  "Fleet Analytics",
  "Vessel Performance",
  "Digital Twin Replay",
  "Reports",
  "Configuration",
];

export default function Sidebar() {

  return (
    <aside
      style={{
        width: "260px",
        height: "100%",
        background: "#06122b",
        borderRight: "1px solid #1e293b",
        padding: "24px 16px",
      }}
    >
      <div
        style={{
          marginBottom: "40px",
        }}
      >
        <h1
          style={{
            margin: 0,
            fontSize: "28px",
            fontWeight: 700,
            color: "#f8fafc",
          }}
        >
          IGO
        </h1>

        <p
          style={{
            marginTop: "8px",
            color: "#94a3b8",
            fontSize: "12px",
          }}
        >
          Crane Intelligence Platform
        </p>
      </div>

      <nav>
        {menuItems.map((item) => (
          <div
            key={item}
            style={{
              padding: "14px 16px",
              borderRadius: "10px",
              marginBottom: "10px",
              cursor: "pointer",
              background:
                item === "Command Center"
                  ? "#0f172a"
                  : "transparent",
            }}
          >
            {item}
          </div>
        ))}
      </nav>
    </aside>
  );
}