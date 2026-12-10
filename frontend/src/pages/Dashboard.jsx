import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../services/api";
import "./Dashboard.css";
import {
  ResponsiveContainer,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  PieChart,
  Pie,
  Cell,
  Legend,
} from "recharts";
function Dashboard() {
 const [showExpenseModal, setShowExpenseModal] = useState(false); 
  const [total, setTotal] = useState(0);
  const [expenses, setExpenses] = useState([]);
  const [loading, setLoading] = useState(true);
  const [categories, setCategories] = useState([]);
  const [filterCategory, setFilterCategory] = useState("");
  const [searchTerm, setSearchTerm] = useState("");
  const [filterStartDate, setFilterStartDate] = useState("");
  const [filterEndDate, setFilterEndDate] = useState("");
  const [categoryName, setCategoryName] = useState("");
  const [editingExpenseId, setEditingExpenseId] = useState(null);
  const [categoryMessage, setCategoryMessage] = useState("");
  const [monthlySummary, setMonthlySummary] = useState([]);
  const [categorySummary, setCategorySummary] = useState([]);
  const [expenseData, setExpenseData] = useState({
    category_id: "",
    amount: "",
    expense_date: "",
    note: "",
  });

  const [expenseMessage, setExpenseMessage] = useState("");
  const [expenseLoading, setExpenseLoading] = useState(false);
  const navigate = useNavigate();

  useEffect(() => {
    fetchDashboard();
  }, [navigate]);
  
async function fetchDashboard() {
  try {
    const [
      totalResponse,
      expenseResponse,
      categoryResponse,
      monthlyResponse,
      categorySummaryResponse,
    ] = await Promise.all([
      api.get("/expenses/total"),
      api.get("/expenses/"),
      api.get("/categories/"),
      api.get("/expenses/summary/monthly"),
      api.get("/expenses/summary/category"),
    ]);

    setTotal(Number(totalResponse.data.total_expenses));
    setExpenses(expenseResponse.data);
    setCategories(categoryResponse.data);
    setMonthlySummary(monthlyResponse.data);
    setCategorySummary(categorySummaryResponse.data);

    console.log("Categories:", categoryResponse.data);
  } catch (error) {
    if (error.response?.status === 401) {
      sessionStorage.removeItem("access_token");
      navigate("/login");
    } else {
      console.error("Dashboard loading failed:", error);
    }
  } finally {
    setLoading(false);
  }
}
async function handleFilterExpenses() {
  try {
    const params = {};

    if (filterCategory) {
      params.category_id = Number(filterCategory);
    }

    if (filterStartDate) {
      params.start_date = filterStartDate;
    }

    if (filterEndDate) {
      params.end_date = filterEndDate;
    }
    if (searchTerm.trim()) {
      params.search = searchTerm.trim();
    }
    const response = await api.get("/expenses/", { params });
    setExpenses(response.data);
  } catch (error) {
    console.error("Filtering expenses failed:", error);
    alert(error.response?.data?.detail || "Could not filter expenses.");
  }
}
function handleClearFilters() {
  setFilterCategory("");
  setFilterStartDate("");
  setFilterEndDate("");
  setSearchTerm("");
  fetchDashboard();
}
function handleExportCSV() {
  if (expenses.length === 0) {
    alert("No expenses available to export.");
    return;
  }

  const headers = [
    "Expense ID",
    "Category ID",
    "Amount",
    "Expense Date",
    "Note",
  ];

  const rows = expenses.map((expense) => [
    expense.expense_id,
    expense.category_id,
    expense.amount,
    expense.expense_date,
    expense.note || "",
  ]);

  const csvContent = [headers, ...rows]
    .map((row) =>
      row.map((value) => `"${String(value).replace(/"/g, '""')}"`).join(","),
    )
    .join("\n");

  const blob = new Blob([csvContent], {
    type: "text/csv;charset=utf-8;",
  });

  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");

  link.href = url;
  link.download = "expense_report.csv";
  link.click();

  URL.revokeObjectURL(url);
}
async function handleDeleteExpense(expenseId) {
  const confirmed = window.confirm(
    "Are you sure you want to delete this expense?",
  );

  if (!confirmed) return;

  try {
    await api.delete(`/expenses/${expenseId}`);

    // Refresh dashboard data
    const [totalResponse, expenseResponse] = await Promise.all([
      api.get("/expenses/total"),
      api.get("/expenses/"),
    ]);

    setTotal(Number(totalResponse.data.total_expenses));
    setExpenses(expenseResponse.data);
  } catch (error) {
    console.error("Delete expense failed:", error);
    alert(error.response?.data?.detail || "Could not delete expense.");
  }
}
const handleEditExpense = (expense) => {
  setEditingExpenseId(expense.expense_id);

  setExpenseData({
    category_id: String(expense.category_id),
    amount: String(expense.amount),
    expense_date: expense.expense_date,
    note: expense.note || "",
  });

  setExpenseMessage("");
  setShowExpenseModal(true);
};
  async function handleAddExpense(event) {
    event.preventDefault();
    setExpenseMessage("");
    setExpenseLoading(true);

    const payload = {
      ...expenseData,
      category_id: Number(expenseData.category_id),
      amount: Number(expenseData.amount),
    };

    try {
      if (editingExpenseId !== null) {
        await api.put(`/expenses/${editingExpenseId}`, payload);
        setExpenseMessage("Expense updated successfully!");
      } else {
        await api.post("/expenses/", payload);
        setExpenseMessage("Expense added successfully!");
      }

      setShowExpenseModal(false);
      setEditingExpenseId(null);

      setExpenseData({
        category_id: "",
        amount: "",
        expense_date: "",
        note: "",
      });

      await fetchDashboard();
    } catch (error) {
      setExpenseMessage(
        error.response?.data?.detail || "Could not save expense.",
      );
    } finally {
      setExpenseLoading(false);
    }
  }
  function handleExpenseChange(event) {
    setExpenseData({
      ...expenseData,
      [event.target.name]: event.target.value,
    });
  }
  async function handleCreateCategory(event) {
    event.preventDefault();
    setCategoryMessage("");

    try {
      const response = await api.post("/categories/", {
        name: categoryName,
      });

      setCategories([...categories, response.data]);
      setCategoryName("");
      setCategoryMessage("Category created successfully!");
    } catch (error) {
      setCategoryMessage(
        error.response?.data?.detail || "Could not create category.",
      );
    }
  }
function handleLogout() {
  sessionStorage.removeItem("access_token");
  navigate("/login", { replace: true });
}
  if (loading) {
    return <p className="dashboard-loading">Loading dashboard...</p>;
  }

  
return (
  <div className="dashboard">
    <aside className="sidebar">
      <h2>₹ ExpenseFlow</h2>
      <nav>
        <a href="/dashboard" className="active">
          Dashboard
        </a>
      </nav>
      <button onClick={handleLogout}>Logout</button>
    </aside>

    <main className="dashboard-main">
      <header className="dashboard-header">
        <div>
          <h1>Good evening!</h1>
          <p>Here's your financial overview.</p>
        </div>
        <button
          className="primary-button"
          onClick={() => {
            setEditingExpenseId(null);
            setExpenseData({
              category_id: "",
              amount: "",
              expense_date: "",
              note: "",
            });
            setExpenseMessage("");
            setShowExpenseModal(true);
          }}
        >
          + Add Expense
        </button>
      </header>

      <div className="summary-grid">
        <section className="summary-card">
          <p>Total Spending</p>
          <h2>
            ₹{" "}
            {total.toLocaleString("en-IN", {
              minimumFractionDigits: 2,
              maximumFractionDigits: 2,
            })}
          </h2>
        </section>

        <section className="count-card">
          <p>Total Transactions</p>
          <h2>{expenses.length}</h2>
        </section>
      </div>
      <div className="analytics-grid">
        <section className="analytics-card">
          <h2>Monthly Spending</h2>

          <ResponsiveContainer width="100%" height={280}>
            <BarChart data={monthlySummary}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="month" />
              <YAxis />
              <Tooltip />
              <Bar dataKey="total" fill="#6366f1" />
            </BarChart>
          </ResponsiveContainer>
        </section>

        <section className="analytics-card">
          <h2>Category-wise Spending</h2>

          <ResponsiveContainer width="100%" height={280}>
            <PieChart>
              <Pie
                data={categorySummary}
                dataKey="total"
                nameKey="category"
                cx="50%"
                cy="50%"
                outerRadius={90}
                label
              >
                {categorySummary.map((entry, index) => (
                  <Cell
                    key={entry.category}
                    fill={
                      ["#6366f1", "#14b8a6", "#f59e0b", "#ec4899", "#8b5cf6"][
                        index % 5
                      ]
                    }
                  />
                ))}
              </Pie>
              <Tooltip />
              <Legend />
            </PieChart>
          </ResponsiveContainer>
        </section>
      </div>
      <div className="dashboard-grid">
        <section className="expenses-section">
          <div className="section-heading">
            <div>
              <h2>Recent Transactions</h2>
              <p>Your latest spending activity</p>
            </div>
            <span>{expenses.length} records</span>
          </div>
          <div className="expense-filters">
            <input
              type="text"
              placeholder="Search expenses..."
              value={searchTerm}
              onChange={(event) => setSearchTerm(event.target.value)}
            />
            <select
              value={filterCategory}
              onChange={(event) => setFilterCategory(event.target.value)}
            >
              <option value="">All Categories</option>
              {categories.map((category) => (
                <option key={category.category_id} value={category.category_id}>
                  {category.name}
                </option>
              ))}
            </select>

            <input
              type="date"
              value={filterStartDate}
              onChange={(event) => setFilterStartDate(event.target.value)}
            />

            <input
              type="date"
              value={filterEndDate}
              onChange={(event) => setFilterEndDate(event.target.value)}
            />
            <button onClick={handleExportCSV}>Export CSV</button>
            <button onClick={handleFilterExpenses}>Apply</button>
            <button onClick={handleClearFilters}>Clear</button>
          </div>
          {expenses.length === 0 ? (
            <p className="empty-state">No expenses recorded yet.</p>
          ) : (
            <div className="expense-list">
              {expenses.slice(0, 5).map((expense) => (
                <div className="expense-item" key={expense.expense_id}>
                  <div className="expense-info">
                    <strong>{expense.note || "Expense"}</strong>
                    <p>{expense.expense_date}</p>
                  </div>

                  <strong className="expense-amount">
                    ₹{" "}
                    {Number(expense.amount).toLocaleString("en-IN", {
                      minimumFractionDigits: 2,
                      maximumFractionDigits: 2,
                    })}
                  </strong>

                  <button
                    className="delete-expense-btn"
                    onClick={() => handleDeleteExpense(expense.expense_id)}
                  >
                    Delete
                  </button>
                  <button onClick={() => handleEditExpense(expense)}>
                    Edit
                  </button>
                </div>
              ))}
            </div>
          )}
        </section>

        <section className="categories-section">
          <div className="section-heading">
            <div>
              <h2>Categories</h2>
              <p>Organize your spending</p>
            </div>
          </div>

          <form onSubmit={handleCreateCategory} className="category-form">
            <input
              type="text"
              placeholder="New category..."
              value={categoryName}
              onChange={(event) => setCategoryName(event.target.value)}
              required
            />
            <button type="submit">Add</button>
          </form>

          {categoryMessage && <p>{categoryMessage}</p>}

          <div className="category-list">
            {categories.map((category) => (
              <span key={category.category_id}>{category.name}</span>
            ))}
          </div>
        </section>
      </div>
    </main>

    {showExpenseModal && (
      <div className="modal-overlay" onClick={() => setShowExpenseModal(false)}>
        <div
          className="expense-modal"
          onClick={(event) => event.stopPropagation()}
        >
          <div className="modal-header">
            <h2>Add New Expense</h2>
            <button type="button" onClick={() => setShowExpenseModal(false)}>
              ×
            </button>
          </div>

          <form onSubmit={handleAddExpense}>
            <label>Category</label>
            <select
              name="category_id"
              value={expenseData.category_id}
              onChange={handleExpenseChange}
              required
            >
              <option value="">Select category</option>
              {categories.map((category) => (
                <option key={category.category_id} value={category.category_id}>
                  {category.name}
                </option>
              ))}
            </select>

            <label>Amount (₹)</label>
            <input
              type="number"
              name="amount"
              placeholder="Enter amount"
              min="0.01"
              step="0.01"
              value={expenseData.amount}
              onChange={handleExpenseChange}
              required
            />

            <label>Expense Date</label>
            <input
              type="date"
              name="expense_date"
              value={expenseData.expense_date}
              onChange={handleExpenseChange}
              required
            />

            <label>Note (Optional)</label>
            <input
              type="text"
              name="note"
              placeholder="e.g. Lunch with friends"
              maxLength="255"
              value={expenseData.note}
              onChange={handleExpenseChange}
            />

            <button
              className="primary-button"
              type="submit"
              disabled={expenseLoading}
            >
              {expenseLoading ? "Saving..." : "Save Expense"}
            </button>
          </form>

          {expenseMessage && <p>{expenseMessage}</p>}
        </div>
      </div>
    )}
  </div>
);

}

export default Dashboard;
