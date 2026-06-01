import TwinViewport from "../TwinViewport";

export default function DashboardShell() {
  return (
    <div
      style={{
        width: "100vw",
        height: "100vh",
        background: "#020617",
        display: "flex",
        flexDirection: "column",
        overflow: "hidden",
      }}
    >
      {/* TOP HEADER */}

      <div
        style={{
          height: "64px",
          borderBottom: "1px solid rgba(255,255,255,0.06)",
          display: "flex",
          alignItems: "center",
          justifyContent: "space-between",
          padding: "0 24px",
          background: "#020817",
        }}
      >
        <div>
          <div
            style={{
              color: "white",
              fontSize: "20px",
              fontWeight: 700,
            }}
          >
            Runtime Vessel Digital Twin
          </div>

          <div
            style={{
              color: "#64748b",
              fontSize: "12px",
              marginTop: "4px",
            }}
          >
            NSD Runtime Topology Reconstruction Engine
          </div>
        </div>

        <div
          style={{
            display: "flex",
            gap: "12px",
          }}
        >
          <Status label="NSD READY" color="#22c55e" />
          <Status label="GEOMETRY LIVE" color="#3b82f6" />
          <Status label="BAPLIE STANDBY" color="#f59e0b" />
        </div>
      </div>

      {/* VIEWPORT */}

      <div
        style={{
          flex: 1,
          overflow: "hidden",
        }}
      >
        <TwinViewport />
      </div>

      {/* BOTTOM STRIP */}

      <div
        style={{
          height: "42px",
          borderTop: "1px solid rgba(255,255,255,0.06)",
          background: "#020817",
          display: "flex",
          alignItems: "center",
          justifyContent: "space-around",
          color: "#94a3b8",
          fontSize: "12px",
          letterSpacing: "0.5px",
        }}
      >
        <span>VESSEL TOPOLOGY ACTIVE</span>
        <span>COORDINATE ENGINE ONLINE</span>
        <span>RUNTIME GEOMETRY CONNECTED</span>
      </div>
    </div>
  );
}

function Status({
  label,
  color,
}: {
  label: string;
  color: string;
}) {
  return (
    <div
      style={{
        height: "34px",
        padding: "0 14px",
        borderRadius: "999px",
        border: `1px solid ${color}55`,
        background: `${color}15`,
        display: "flex",
        alignItems: "center",
        color,
        fontSize: "11px",
        fontWeight: 700,
      }}
    >
      {label}
    </div>
  );
}