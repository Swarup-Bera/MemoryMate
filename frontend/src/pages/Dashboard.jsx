import { useEffect, useState, useContext } from "react";
import { getPatientDashboard, getFamilyDashboard } from "../api/dashboard";
import { AuthContext } from "../context/AuthContext";
import Navbar from "../components/Navbar";

export default function Dashboard() {
  const { user } = useContext(AuthContext);
  const [message, setMessage] = useState("");

  useEffect(() => {
    if (!user) return;

    const fetchData = async () => {
      try {
        const res =
          user.category === "patient"
            ? await getPatientDashboard()
            : await getFamilyDashboard();

        setMessage(res.data.message);
      } catch {
        setMessage("Access denied");
      }
    };

    fetchData();
  }, [user]);

  return (
    <div>
      <Navbar />
      <h2>Dashboard</h2>
      <h3>Welcome {user?.name}</h3>
      <p>{message}</p>
    </div>
  );
}
