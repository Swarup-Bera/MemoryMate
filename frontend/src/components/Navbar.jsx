import { useContext } from "react";
import { Link } from "react-router-dom";
import { AuthContext } from "../context/AuthContext";

export default function Navbar() {
  const { user, logout } = useContext(AuthContext);

  return (
    <nav style={{ padding: "10px", borderBottom: "1px solid gray" }}>
      <Link to="/">Home</Link>
      {" | "}

      {user ? (
        <>
          <Link to="/dashboard">Dashboard</Link>
          {" | "}
          <Link to="/profile">Profile</Link>
          {" | "}
          <Link to="/change-password">Change Password</Link>
          {" | "}
          <button onClick={logout}>Logout</button>
        </>
      ) : (
        <>
          <Link to="/login">Login</Link>
          {" | "}
          <Link to="/signup">Signup</Link>
        </>
      )}
    </nav>
  );
}
