import api from "./axios";

export const getPatientDashboard = () => api.get("/dashboard/patient");

export const getFamilyDashboard = () => api.get("/dashboard/family");
