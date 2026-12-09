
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

  // Sample shipment data for dashboard design
  const shipments = [
    { id: "SHP001", route: "Hyderabad → Mumbai", delay: 2, risk: "High" },
    { id: "SHP002", route: "Delhi → Chennai", delay: 1, risk: "Medium" },
    { id: "SHP003", route: "Bengaluru → Pune", delay: 0, risk: "Low" },
    { id: "SHP004", route: "Mumbai → Delhi", delay: 4, risk: "High" },
  ];

  const recommendations = [
    {
      title: "Air Freight",
      description: "Use faster air transportation to reduce shipment delay.",
      cost: "₹15,000",
      delivery: "2 days",
      impact: "Faster Delivery",
    },
    {
      title: "Secondary Supplier",
      description: "Transfer the order to an alternative supplier.",
      cost: "10% premium",
      delivery: "3 days",
      impact: "Alternative Supply",
    },
    {
      title: "Delay Product Launch",
      description: "Adjust the product launch date to accommodate the delay.",
      cost: "To be evaluated",
      delivery: "As scheduled",
      impact: "Avoid Urgent Shipping",
    },
  ];

  const history = [
    {
      id: "DEC001",
      shipment: "SHP001",
      decision: "Air Freight",
      outcome: "Pending",
    },
    {
      id: "DEC002",
      shipment: "SHP002",
      decision: "Secondary Supplier",
      outcome: "Successful",
    },
    {
      id: "DEC003",
      shipment: "SHP003",
      decision: "Current Route",
      outcome: "Completed",
    },
  ];

  const getRiskClass = (risk) => {
    return `status ${risk.toLowerCase()}-risk`;
  };

  return (
    <div className="app-container">
      <aside className="sidebar">
        <h2 className="logo">SupplyPrescript</h2>
        <p className="sidebar-subtitle">Decision Intelligence</p>

        <nav>
          {menuItems.map((item) => (
            <button
              key={item}
              className={`nav-item ${
                activePage === item ? "active" : ""
              }`}
              onClick={() => setActivePage(item)}
            >
              {item}
            </button>
          ))}
        </nav>

        <div className="sidebar-footer">
          Supply Chain Analytics
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div>
            <h1>{activePage}</h1>
            <p>Closed-Loop Prescriptive Analytics Platform</p>
          </div>
          <div className="user-profile">Admin</div>
        </header>

        {/* OVERVIEW */}
        {activePage === "Overview" && (
          <>
            <section className="welcome-section">
              <h2>Welcome to SupplyPrescript</h2>
              <p>
                Monitor shipment performance and make smarter
                supply chain decisions.
              </p>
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
                        <td>{shipment.delay} Days</td>
                        <td>
                          <span className={getRiskClass(shipment.risk)}>
                            {shipment.risk} Risk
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

        {/* PREDICTIONS */}
        {activePage === "Predictions" && (
          <section className="content-card">
            <h2>Shipment Delay Predictions</h2>
            <p>
              Review predicted shipment delays and identify
              shipments that require attention.
            </p>

            <div className="table-wrapper">
              <table>
                <thead>
                  <tr>
                    <th>Shipment ID</th>
                    <th>Route</th>
                    <th>Predicted Delay</th>
                    <th>Risk Level</th>
                  </tr>
                </thead>

                <tbody>
                  {shipments.map((shipment) => (
                    <tr key={shipment.id}>
                      <td>{shipment.id}</td>
                      <td>{shipment.route}</td>
                      <td>{shipment.delay} Days</td>
                      <td>
                        <span className={getRiskClass(shipment.risk)}>
                          {shipment.risk} Risk
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            <p className="placeholder-message">
              These are sample predictions. Actual model results
              will be connected through the backend API later.
            </p>
          </section>
        )}

        {/* RECOMMENDATIONS */}
        {activePage === "Recommendations" && (
          <section className="content-card">
            <h2>Alternative Business Recommendations</h2>
            <p>
              Compare possible actions for managing shipment delays.
            </p>

            <div className="recommendation-grid">
              {recommendations.map((item) => (
                <div className="recommendation-card" key={item.title}>
                  <h3>{item.title}</h3>
                  <p>{item.description}</p>

                  <div className="recommendation-details">
                    <p><strong>Estimated Cost:</strong> {item.cost}</p>
                    <p><strong>Delivery:</strong> {item.delivery}</p>
                  </div>

                  <span className="status low-risk">
                    {item.impact}
                  </span>
                </div>
              ))}
            </div>
          </section>
        )}

        {/* HISTORY */}
        {activePage === "History" && (
          <section className="content-card">
            <h2>Decision History</h2>
            <p>
              Review previously selected shipment decisions
              and their outcomes.
            </p>

            <div className="table-wrapper">
              <table>
                <thead>
                  <tr>
                    <th>Decision ID</th>
                    <th>Shipment ID</th>
                    <th>Selected Decision</th>
                    <th>Outcome</th>
                  </tr>
                </thead>

                <tbody>
                  {history.map((item) => (
                    <tr key={item.id}>
                      <td>{item.id}</td>
                      <td>{item.shipment}</td>
                      <td>{item.decision}</td>
                      <td>
                        <span className="status low-risk">
                          {item.outcome}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            <p className="placeholder-message">
              Sample records only. Actual decision history will
              be loaded from PostgreSQL later.
            </p>
          </section>
        )}
      </main>
    </div>
  );
}

export default App;
