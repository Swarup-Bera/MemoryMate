import { useState } from "react";
import { changePassword } from "../api/auth";
import Navbar from "../components/Navbar";

export default function ChangePassword() {
  const [oldPassword, setOldPassword] = useState("");
  const [newPassword, setNewPassword] = useState("");

  const handleChange = async () => {
    try {
      await changePassword({
        old_password: oldPassword,
        new_password: newPassword,
      });

      alert("Password changed successfully");
    } catch {
      alert("Error changing password");
    }
  };

  return (
    <div>
      <Navbar />
      <h2>Change Password</h2>

      <input
        type="password"
        placeholder="Old Password"
        onChange={(e) => setOldPassword(e.target.value)}
      />
      <br />

      <input
        type="password"
        placeholder="New Password"
        onChange={(e) => setNewPassword(e.target.value)}
      />
      <br />

      <button onClick={handleChange}>Change</button>
    </div>
  );
}
