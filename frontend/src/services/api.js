import axios from "axios";

const api = axios.create({
  baseURL: "http://127.0.0.1:8000",
  headers: {
    "Content-Type": "application/json",
  },
});

export const adaptMessage = async (data) => {
  const response = await api.post("/adapt", data);
  return response.data;
};

export default api;