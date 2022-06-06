import axios from "axios";

const createAxios = (options) => {
  const axiosInstance = axios.create({
    ...options,
    baseURL: process.env.VUE_APP_API_URL,
  });

  return axiosInstance;
};

export default createAxios;
