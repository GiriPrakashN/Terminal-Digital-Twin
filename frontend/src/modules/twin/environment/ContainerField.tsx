export default function ContainerField() {

  const containers = [];

  for (let x = -50; x < 50; x += 6) {

    for (let z = -8; z < 8; z += 4) {

      const height =
        Math.random() * 4 + 1;

      for (
        let y = 0;
        y < height;
        y++
      ) {

        containers.push(
          <mesh
            key={`${x}-${y}-${z}`}
            position={[
              x,
              y * 2 + 2,
              z + 16,
            ]}
          >
            <boxGeometry
              args={[5, 2, 2.4]}
            />

            <meshStandardMaterial
              color={
                [
                  "#2563eb",
                  "#dc2626",
                  "#f59e0b",
                  "#475569",
                  "#0f766e",
                ][
                  Math.floor(
                    Math.random() * 5
                  )
                ]
              }
              metalness={0.4}
              roughness={0.7}
            />
          </mesh>
        );
      }
    }
  }

  return <>{containers}</>;
}