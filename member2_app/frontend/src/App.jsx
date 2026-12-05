
import { useState } from "react";
import "./App.css";

function App() {
  const [activePage, setActivePage] = useState("Overview");

  const menuItems = [
    "Overview",
    "Predictions",
    "Recommendations",
    "History",
  ];

  const shipments = [
    { id: "SHP001", route: "Hyderabad → Mumbai", delay: "2 Days", status: "High Risk" },
    { id: "SHP002", route: "Delhi → Chennai", delay: "1 Day", status: "Medium Risk" },
    { id: "SHP003", route: "Bengaluru → Pune", delay: "0 Days", status: "Low Risk" },
  ];

  const recommendations = [
    { title: "Switch to Express Delivery", detail: "Reduce expected delay by 2 days", impact: "High Impact" },
    { title: "Change Transport Route", detail: "Reduce transportation cost by 12%", impact: "Cost Saving" },
    { title: "Keep Current Route", detail: "No major changes required", impact: "Low Risk" },
  ];

  return (
    <div className="app-container">
      <aside className="sidebar">
        <h2 className="logo">SupplyPrescript</h2>
        <p className="sidebar-subtitle">Decision Intelligence</p>

        <nav>
          {menuItems.map((item) => (
            <button
              key={item}
              className={`nav-item ${activePage === item ? "active" : ""}`}
              onClick={() => setActivePage(item)}
            >
              {item}
            </button>
          ))}
        </nav>

        <div className="sidebar-footer">Supply Chain Analytics</div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div>
            <h1>{activePage}</h1>
            <p>Closed-Loop Prescriptive Analytics Platform</p>
          </div>
          <div className="user-profile">Admin</div>
        </header>

        {activePage === "Overview" && (
          <>
            <section className="welcome-section">
              <h2>Welcome to SupplyPrescript</h2>
              <p>Monitor shipment performance and make smarter decisions.</p>
            </section>

            <section className="stats-grid">
              <div className="stat-card">
                <p>Total Shipments</p>
                <h2>1,250</h2>
                <span>Overall shipments</span>
              </div>
              <div className="stat-card">
                <p>Predicted Delays</p>
                <h2>86</h2>
                <span>Shipments at risk</span>
              </div>
              <div className="stat-card">
                <p>Recommendations</p>
                <h2>42</h2>
                <span>Actions available</span>
              </div>
              <div className="stat-card">
                <p>Potential Savings</p>
                <h2>₹1.8L</h2>
                <span>Estimated savings</span>
              </div>
            </section>

            <section className="content-card">
              <h2>Recent Shipment Predictions</h2>
              <div className="table-wrapper">
                <table>
                  <thead>
                    <tr>
                      <th>Shipment ID</th>
                      <th>Route</th>
                      <th>Predicted Delay</th>
                      <th>Risk Status</th>
                    </tr>
                  </thead>
                  <tbody>
                    {shipments.map((shipment) => (
                      <tr key={shipment.id}>
                        <td>{shipment.id}</td>
                        <td>{shipment.route}</td>
                        <td>{shipment.delay}</td>
                        <td>
                          <span className={`status ${shipment.status.toLowerCase().replace(" ", "-")}`}>
                            {shipment.status}
                          </span>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </section>
          </>
        )}

        {activePage === "Predictions" && (
          <section className="content-card">
            <h2>Shipment Predictions</h2>
            <p>View predicted shipment delays and risk levels.</p>
            <p className="placeholder-message">Prediction results will be connected to the backend API.</p>
          </section>
        )}

        {activePage === "Recommendations" && (
          <section className="content-card">
            <h2>Recommended Actions</h2>
            <p>Review possible actions to improve shipment performance.</p>
            <div className="recommendation-grid">
              {recommendations.map((item) => (
                <div className="recommendation-card" key={item.title}>
                  <h3>{item.title}</h3>
                  <p>{item.detail}</p>
                  <span className="status low-risk">{item.impact}</span>
                </div>
              ))}
            </div>
          </section>
        )}

        {activePage === "History" && (
          <section className="content-card">
            <h2>Decision History</h2>
            <p>Previously executed decisions will appear here.</p>
            <p className="placeholder-message">Decision records will be connected to PostgreSQL.</p>
          </section>
        )}
      </main>
    </div>
  );
}

export default App;
