import { useContext } from "react";
import { AuthContext } from "../context/AuthContext";
import Navbar from "../components/Navbar";

export default function Profile() {
  const { user } = useContext(AuthContext);

  if (!user) return null;

  return (
    <div>
      <Navbar />
      <h2>Profile</h2>
      <p>Email: {user.email}</p>
      <p>Username: {user.username}</p>
      <p>Name: {user.name}</p>
      <p>Role: {user.category}</p>
      <p>Location: {user.location}</p>
      <p>Bio: {user.bio}</p>
    </div>
  );
}
