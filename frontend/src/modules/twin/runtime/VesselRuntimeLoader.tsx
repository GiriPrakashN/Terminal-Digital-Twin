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
  "a5c5b9fb-da9e-4b55-9ca3-f1d42abb547a",
);

        const geometry =
  response.slots.map(
    (slot: any) => ({
      bay_number:
        slot.bay_number,

      row_number:
        slot.row_number,

      tier_number:
        slot.tier_number,

      coordinates: {
        x:
          slot.coordinates.x,

        y:
          slot.coordinates.y,

        z:
          slot.coordinates.z,
      },
    }),
  );

console.log(
  "Topology Response",
  response,
);

console.log(
  "Geometry Count",
  geometry.length,
);  

setGeometry(
  geometry,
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