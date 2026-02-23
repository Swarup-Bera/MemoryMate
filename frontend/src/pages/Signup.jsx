import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { signup } from "../api/auth";
import Navbar from "../components/Navbar";

export default function Signup() {
  const navigate = useNavigate();

  const [formData, setFormData] = useState({
    email: "",
    username: "",
    name: "",
    password: "",
    gender: "",
    category: "patient",
    dob: "",
    bio: "",
    location: "",
    profile_pic: "",
  });

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  const handleSignup = async () => {
    try {
      await signup(formData);
      alert("Signup successful");
      navigate("/login");
    } catch {
      alert("Signup failed");
    }
  };

  return (
    <div>
      <Navbar />
      <h2>Signup</h2>

      <input name="email" placeholder="Email" onChange={handleChange} />
      <input name="username" placeholder="Username" onChange={handleChange} />
      <input name="name" placeholder="Full Name" onChange={handleChange} />
      <input
        type="password"
        name="password"
        placeholder="Password"
        onChange={handleChange}
      />
      <input name="gender" placeholder="Gender" onChange={handleChange} />
      <input type="date" name="dob" onChange={handleChange} />
      <input name="location" placeholder="Location" onChange={handleChange} />
      <input name="bio" placeholder="Bio" onChange={handleChange} />

      <select name="category" onChange={handleChange}>
        <option value="patient">Patient</option>
        <option value="family">Family</option>
      </select>

      <button onClick={handleSignup}>Signup</button>
    </div>
  );
}
