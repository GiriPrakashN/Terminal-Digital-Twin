import TwinViewport from "../modules/twin/viewport/TwinViewport";

export default function Dashboard() {
  return (
    <div
      style={{
        width: "100vw",
        height: "100vh",
        overflow: "hidden",
        background: "#020617",
      }}
    >
      <TwinViewport />
    </div>
  );
}