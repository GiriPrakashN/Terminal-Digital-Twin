export default function OceanSurface() {

  return (

    <mesh
      rotation={[
        -Math.PI / 2,
        0,
        0,
      ]}
      position={[0, -10, 0]}
      receiveShadow
    >

      <planeGeometry
        args={[4000, 4000]}
      />

      <meshStandardMaterial
        color="#071426"
        metalness={0.92}
        roughness={0.22}
      />

    </mesh>
  );
}