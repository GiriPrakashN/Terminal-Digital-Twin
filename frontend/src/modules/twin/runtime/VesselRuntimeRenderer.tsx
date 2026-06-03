import * as THREE from "three";
import { Text } from "@react-three/drei";

type GeometryItem = {
  bay_number: number;
  row_number: number;
  row_side: string;
  tier_number: number;

  coordinates: {
    x: number;
    y: number;
    z: number;
  };
};

type Props = {
  geometry: GeometryItem[];
};

export default function VesselRuntimeRenderer({
  geometry,
}: Props) {

  const visibleGeometry =
    geometry.filter(
      (slot) =>
        slot.tier_number >= 82,
    );

  const vesselLength =
    Math.max(
      ...geometry.map(
        (g) => g.coordinates.x,
      ),
    ) + 40;

  const bayRows =
    visibleGeometry.reduce(
      (
        accumulator,
        slot,
      ) => {

        if (
          !accumulator[
            slot.bay_number
          ]
        ) {
          accumulator[
            slot.bay_number
          ] = new Set();
        }

        accumulator[
          slot.bay_number
        ].add(
          slot.row_number,
        );

        return accumulator;

      },
      {} as Record<
        number,
        Set<number>
      >,
    );

  const vesselWidth =
    Math.max(
      ...Object.values(
        bayRows,
      ).map(
        (rows) =>
          rows.size * 2.5,
      ),
    ) + 8;

  const bayNumbers =
    Object.keys(
      bayRows,
    )
      .map(Number)
      .sort(
        (a, b) =>
          a - b,
      );

  return (

    <group
      position={[
        -vesselLength / 2,
        -8,
        0,
      ]}
      rotation={[
        0,
        -0.04,
        0,
      ]}
    >

      {/* =========================================
          HULL
      ========================================= */}

      {
        (() => {

          const hullShape =
            new THREE.Shape();

          hullShape.moveTo(
            0,
            -20,
          );

          hullShape.quadraticCurveTo(
            12,
            10,
            42,
            24,
          );

          hullShape.lineTo(
            vesselLength - 55,
            24,
          );

          hullShape.quadraticCurveTo(
            vesselLength - 10,
            20,
            vesselLength,
            8,
          );

          hullShape.lineTo(
            vesselLength,
            -22,
          );

          hullShape.lineTo(
            0,
            -20,
          );

          hullShape.closePath();

          const hullGeometry =
            new THREE.ExtrudeGeometry(
              hullShape,
              {
                depth:
                  vesselWidth,
                bevelEnabled:
                  false,
              },
            );

          hullGeometry.center();

          return (

            <mesh
              geometry={
                hullGeometry
              }
              rotation={[
                Math.PI / 2,
                0,
                0,
              ]}
              position={[
                vesselLength / 2,
                -8,
                -vesselWidth / 2,
              ]}
              castShadow
              receiveShadow
            >

              <meshStandardMaterial
                color="#111827"
                metalness={0.8}
                roughness={0.35}
              />

            </mesh>
          );
        })()
      }

      {/* =========================================
          WATERLINE
      ========================================= */}

      <mesh
        position={[
          vesselLength / 2,
          -18,
          0,
        ]}
      >

        <boxGeometry
          args={[
            vesselLength - 12,
            1.2,
            vesselWidth - 2,
          ]}
        />

        <meshStandardMaterial
          color="#991b1b"
        />

      </mesh>

      {/* =========================================
          DECK
      ========================================= */}

      <mesh
        position={[
          vesselLength / 2,
          3,
          0,
        ]}
        receiveShadow
      >

        <boxGeometry
          args={[
            vesselLength,
            1.2,
            vesselWidth,
          ]}
        />

        <meshStandardMaterial
          color="#94a3b8"
          metalness={0.45}
          roughness={0.7}
        />

      </mesh>

      {/* =========================================
          BAY FRAMES
      ========================================= */}

      {
        bayNumbers.map(
          (
            bay,
            index,
          ) => {

            const rows =
              bayRows[
                bay
              ];

            const bayWidth =
              rows.size *
              2.5;

            const x =
              bay *
              6;

            return (

              <group
                key={bay}
              >

                <mesh
                  position={[
                    x,
                    4.5,
                    0,
                  ]}
                >

                  <boxGeometry
                    args={[
                      5.8,
                      0.15,
                      bayWidth,
                    ]}
                  />

                  <meshStandardMaterial
                    color="#0ea5e9"
                    wireframe
                  />

                </mesh>

                <Text
                  position={[
                    x,
                    7,
                    bayWidth /
                      2 +
                      3,
                  ]}
                  fontSize={
                    1.6
                  }
                  color="#ffffff"
                >
                  {bay}
                </Text>

              </group>
            );
          },
        )
      }

      {/* =========================================
    SLOT GUIDES
========================================= */}

{
  visibleGeometry.map(
    (slot, index) => (

      <mesh
        key={`slot-${index}`}
        position={[
          slot.coordinates.x,
          5 +
            (
              (slot.tier_number - 80)
              * 1.2
            ),
          (
            slot.row_number - 4
          ) * 2.5,
        ]}
      >

        <boxGeometry
          args={[
            5.5,
            2.4,
            2.2,
          ]}
        />

        <meshStandardMaterial
          color="#22c55e"
          wireframe
        />

      </mesh>

    ),
  )
}
      {/* =========================================
          BRIDGE
      ========================================= */}

      <group
        position={[
          vesselLength - 60,
          6,
          0,
        ]}
      >

        <mesh>

          <boxGeometry
            args={[
              20,
              22,
              16,
            ]}
          />

          <meshStandardMaterial
            color="#e5e7eb"
          />

        </mesh>

        <mesh
          position={[
            0,
            12,
            0,
          ]}
        >

          <boxGeometry
            args={[
              10,
              6,
              8,
            ]}
          />

          <meshStandardMaterial
            color="#d1d5db"
          />

        </mesh>

      </group>

    </group>
  );
}