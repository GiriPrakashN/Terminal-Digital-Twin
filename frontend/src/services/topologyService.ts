import axios from "axios";

const API_BASE =
  "http://127.0.0.1:8000/api/v1";

export async function fetchVesselGeometry(
  vesselId: string,
) {

  const response =
    await axios.get(
      `${API_BASE}/topology/vessel/${vesselId}/geometry`,
    );

  return response.data;
}