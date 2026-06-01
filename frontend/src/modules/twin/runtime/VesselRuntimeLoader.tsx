import { useEffect } from "react";

import { useState } from "react";

import { fetchVesselGeometry }
  from "../../../services/topologyService";

import VesselRuntimeRenderer
  from "./VesselRuntimeRenderer";


type GeometryPayload = {
  geometry: any[];
};

export default function VesselRuntimeLoader() {

  const [
    geometry,
    setGeometry,
  ] = useState<any[]>([]);

  useEffect(() => {

    async function loadGeometry() {

      try {

        const response =
          await fetchVesselGeometry(
            "de3b2f65-9435-45e3-adf3-b7c4f9edf9b5",
          );

        setGeometry(
          response.geometry,
        );

      } catch (error) {

        console.error(
          "Failed to load vessel geometry",
          error,
        );
      }
    }

    loadGeometry();

  }, []);

  if (
    geometry.length === 0
  ) {
    return null;
  }

  return (
    <VesselRuntimeRenderer
      geometry={geometry}
    />
  );
}