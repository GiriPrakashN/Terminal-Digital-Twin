type Props = {

  x: number;

  y: number;

  z: number;

  rowSide: string;
};

export default function BayRowRenderer({
  x,
  y,
  z,
  rowSide,
}: Props) {

  /**
   * =========================================
   * ROW COLORING
   * =========================================
   */

  const rowColor =
    rowSide === "PORT"
      ? "#2563eb"
      : "#16a34a";

  /**
   * =========================================
   * RUNTIME ROW STRIP
   * =========================================
   */

  return (

    <mesh
      position={[
        x,
        z + 1,
        y,
      ]}
      castShadow
      receiveShadow
    >

      <boxGeometry
        args={[
          5.8,
          1.6,
          2.1,
        ]}
      />

      <meshStandardMaterial
        color={rowColor}
        metalness={0.55}
        roughness={0.42}
        emissive={rowColor}
        emissiveIntensity={0.18}
      />

    </mesh>
  );
}