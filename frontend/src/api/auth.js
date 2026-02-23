import api from "./axios";

export const signup = (data) => api.post("/auth/signup", data);

export const login = (username, password) => {
  const formData = new URLSearchParams();
  formData.append("username", username);
  formData.append("password", password);

  return api.post("/auth/token", formData, {
    headers: {
      "Content-Type": "application/x-www-form-urlencoded",
    },
  });
};

export const getProfile = () => api.get("/auth/profile");

export const updateProfile = (username, data) =>
  api.put(`/auth/${username}`, data);

export const changePassword = (data) => api.put("/auth/change-password", data);

export const deleteAccount = () => api.delete("/auth/delete-account");
