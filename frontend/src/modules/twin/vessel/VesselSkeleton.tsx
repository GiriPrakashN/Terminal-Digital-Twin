import * as THREE from "three";

type Props = {
  totalBays: number;
};

export default function VesselSkeleton({
  totalBays,
}: Props) {

  /**
   * =========================================
   * DIMENSIONS
   * =========================================
   */

  const baySpacing = 4.4;

  const vesselLength =
    totalBays * baySpacing;

  const vesselWidth = 26;

  /**
   * =========================================
   * MATERIALS
   * =========================================
   */

  const hullMaterial =
    new THREE.MeshStandardMaterial({
      color: "#103b6d",
      emissive: "#0b1f38",
      emissiveIntensity: 0.25,
      metalness: 0.72,
      roughness: 0.38,
    });

  const redHullMaterial =
    new THREE.MeshStandardMaterial({
      color: "#7f1111",
      emissive: "#2a0808",
      emissiveIntensity: 0.12,
      metalness: 0.24,
      roughness: 0.68,
    });

  const deckMaterial =
    new THREE.MeshStandardMaterial({
      color: "#94a3b8",
      emissive: "#0f172a",
      emissiveIntensity: 0.08,
      roughness: 0.74,
    });

  const bridgeMaterial =
    new THREE.MeshStandardMaterial({
      color: "#dce6f2",
      emissive: "#475569",
      emissiveIntensity: 0.05,
      roughness: 0.82,
    });

  /**
   * =========================================
   * CONTAINER COLORS
   * =========================================
   */

  const containerColors = [
    "#2563eb",
    "#475569",
    "#b45309",
    "#7c2d12",
    "#1d4ed8",
    "#374151",
    "#9a3412",
  ];

  /**
   * =========================================
   * CONTAINER GENERATION
   * =========================================
   */

  const containers = [];

  for (let bay = 0; bay < totalBays; bay++) {

    const x =
      -vesselLength / 2 +
      bay * baySpacing;

    const stackHeight =
      2 + (bay % 4);

    for (
      let stack = 0;
      stack < stackHeight;
      stack++
    ) {

      for (
        let row = -2;
        row <= 2;
        row++
      ) {

        if (
          Math.abs(row) === 2 &&
          stack > 1
        ) {
          continue;
        }

        containers.push(

          <mesh
            key={`${bay}-${stack}-${row}`}
            position={[
              x,
              6 + stack * 2.3,
              row * 4.2,
            ]}
            castShadow
            receiveShadow
          >

            <boxGeometry
              args={[
                4,
                2.1,
                2.4,
              ]}
            />

            <meshStandardMaterial
              color={
                containerColors[
                  (
                    bay +
                    stack +
                    row +
                    10
                  ) %
                    containerColors.length
                ]
              }
              metalness={0.35}
              roughness={0.72}
            />

          </mesh>
        );
      }
    }
  }

  /**
   * =========================================
   * COMPONENT
   * =========================================
   */

  return (

    <group
      position={[-10, -4.5, -6]}
      rotation={[0, -0.18, 0]}
    >

      {/* =====================================
          MAIN HULL
      ====================================== */}

      <mesh
        castShadow
        receiveShadow
      >

        <boxGeometry
          args={[
            vesselLength,
            10,
            vesselWidth,
          ]}
        />

        <primitive
          object={hullMaterial}
          attach="material"
        />

      </mesh>

      {/* =====================================
          RED LOWER HULL
      ====================================== */}

      <mesh
        position={[0, -4.8, 0]}
        castShadow
        receiveShadow
      >

        <boxGeometry
          args={[
            vesselLength - 4,
            3,
            vesselWidth - 2,
          ]}
        />

        <primitive
          object={redHullMaterial}
          attach="material"
        />

      </mesh>

      {/* =====================================
          BOW
      ====================================== */}

      <mesh
        position={[
          vesselLength / 2 + 12,
          -0.4,
          0,
        ]}
        rotation={[
          0,
          -0.42,
          0,
        ]}
        castShadow
      >

        <boxGeometry
          args={[
            24,
            10,
            vesselWidth - 2,
          ]}
        />

        <primitive
          object={hullMaterial}
          attach="material"
        />

      </mesh>

      {/* =====================================
          MAIN DECK
      ====================================== */}

      <mesh
        position={[0, 5.4, 0]}
        receiveShadow
      >

        <boxGeometry
          args={[
            vesselLength - 12,
            0.8,
            vesselWidth - 4,
          ]}
        />

        <primitive
          object={deckMaterial}
          attach="material"
        />

      </mesh>

      {/* =====================================
          BRIDGE BASE
      ====================================== */}

      <mesh
        position={[
          vesselLength / 2 - 28,
          13,
          0,
        ]}
        castShadow
        receiveShadow
      >

        <boxGeometry
          args={[
            10,
            12,
            10,
          ]}
        />

        <primitive
          object={bridgeMaterial}
          attach="material"
        />

      </mesh>

      {/* =====================================
          BRIDGE TOP
      ====================================== */}

      <mesh
        position={[
          vesselLength / 2 - 28,
          19,
          0,
        ]}
        castShadow
      >

        <boxGeometry
          args={[
            6,
            2,
            6,
          ]}
        />

        <meshStandardMaterial
          color="#f8fafc"
          emissive="#94a3b8"
          emissiveIntensity={0.08}
        />

      </mesh>

      {/* =====================================
          STS TEXT
      ====================================== */}

      <mesh
        position={[
          12,
          -1.2,
          vesselWidth / 2 + 0.2,
        ]}
        rotation={[0, 0, 0]}
      >

        <planeGeometry
          args={[24, 8]}
        />

        <meshBasicMaterial
          color="#dbeafe"
        />

      </mesh>

      {/* =====================================
          CONTAINERS
      ====================================== */}

      {containers}

    </group>
  );
}