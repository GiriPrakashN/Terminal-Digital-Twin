import { Canvas } from "@react-three/fiber";

import {
  OrbitControls,
  Environment,
} from "@react-three/drei";

import VesselRuntimeLoader
  from "../runtime/VesselRuntimeLoader";

export default function TwinViewport() {

  return (

    <div
      style={{
        width: "100vw",
        height: "100vh",
        background: "#020617",
      }}
    >

      <Canvas
        shadows
        camera={{
          position: [0, 140, 420],
          fov: 38,
          near: 0.1,
          far: 5000,
        }}
      >

        {/* =====================================
            BACKGROUND
        ===================================== */}

        <color
          attach="background"
          args={["#020617"]}
        />

        {/* =====================================
            LIGHTING
        ===================================== */}

        <ambientLight
          intensity={1.8}
        />

        <directionalLight
          position={[120, 140, 80]}
          intensity={2.8}
          castShadow
          shadow-mapSize-width={4096}
          shadow-mapSize-height={4096}
        />

        <hemisphereLight
          intensity={1.2}
          color="#dbeafe"
          groundColor="#082f49"
        />

        {/* =====================================
            OCEAN
        ===================================== */}

        <mesh
          rotation={[
            -Math.PI / 2,
            0,
            0,
          ]}
          position={[0, -22, 0]}         receiveShadow
        >

          <planeGeometry
            args={[4000, 4000]}
          />

          <meshStandardMaterial
            color="#0f172a"
            metalness={0.85}
            roughness={0.22}
          />

        </mesh>

        {/* =====================================
            VESSEL
        ===================================== */}

        <VesselRuntimeLoader />

        {/* =====================================
            CONTROLS
        ===================================== */}

        <OrbitControls
  enableDamping
  dampingFactor={0.08}
  target={[120, 0, 0]}
  maxPolarAngle={
    Math.PI / 2.05
  }
  minDistance={120}
  maxDistance={900}
/>

        {/* =====================================
            ENVIRONMENT
        ===================================== */}

        <Environment
          preset="city"
        />

      </Canvas>

    </div>
  );
}