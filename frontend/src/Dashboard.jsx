import React, { useEffect, useState } from 'react';
import api from './api';
import { useNavigate } from 'react-router-dom';

/**
 * Dashboard Component
 * Manages the main task application interface, including CRUD operations,
 * user authentication state, and protected route logic.
 */
function Dashboard() {
  // ==========================================
  // 1. STATE MANAGEMENT
  // ==========================================
  
  // Data State
  const [tasks, setTasks] = useState([]);
  const [userEmail, setUserEmail] = useState('User');
  
  // Create Task Form State
  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  
  // Inline Editing State
  const [editingId, setEditingId] = useState(null);
  const [editTitle, setEditTitle] = useState('');
  const [editDesc, setEditDesc] = useState('');

  const navigate = useNavigate();

  // ==========================================
  // 2. LIFECYCLE & AUTHENTICATION
  // ==========================================

  useEffect(() => {
    // Extract user identity from the JWT payload stored in localStorage
    const token = localStorage.getItem('token');
    if (token) {
      try {
        // Standard Base64 decoding of the JWT payload segment
        const payload = JSON.parse(atob(token.split('.')[1]));
        setUserEmail(payload.full_name || payload.sub);
      } catch (e) {
        console.error("Critical: Failed to decode authentication token");
      }
    }
    fetchTasks();
  }, []);

  // ==========================================
  // 3. CORE CRUD OPERATIONS
  // ==========================================

  /**
   * Fetches all tasks associated with the current user role.
   * Redirects to login if the session is invalid.
   */
  const fetchTasks = async () => {
    try {
      const response = await api.get('/tasks/');
      setTasks(response.data);
    } catch (error) {
      navigate('/');
    }
  };

  /**
   * Persists a new task to the database.
   */
  const handleAddTask = async (e) => {
    e.preventDefault();
    if (!title) return;
    try {
      await api.post('/tasks/', { title, description });
      setTitle('');
      setDescription('');
      fetchTasks();
    } catch (error) {
      alert('Action Failed: Unable to create task.');
    }
  };

  /**
   * Initializes the inline edit mode for a specific task.
   */
  const startEdit = (task) => {
    setEditingId(task.id);
    setEditTitle(task.title);
    setEditDesc(task.description || '');
  };

  /**
   * Discards pending changes and exits edit mode.
   */
  const cancelEdit = () => {
    setEditingId(null);
    setEditTitle('');
    setEditDesc('');
  };

  /**
   * Submits updated task data to the versioned PUT endpoint.
   */
  const handleUpdate = async (id) => {
    try {
      await api.put(`/tasks/${id}`, { 
        title: editTitle, 
        description: editDesc 
      });
      setEditingId(null);
      fetchTasks(); 
    } catch (error) {
      alert('Action Failed: Unable to update task.');
    }
  };

  /**
   * Removes a task record after user confirmation.
   */
  const handleDelete = async (id) => {
    if(!window.confirm("Are you sure you want to permanently delete this task?")) return;
    try {
      await api.delete(`/tasks/${id}`);
      fetchTasks();
    } catch (error) {
      alert('Action Failed: Unable to delete task.');
    }
  };

  /**
   * Destroys the local session and redirects to the landing page.
   */
  const handleLogout = () => {
    localStorage.removeItem('token');
    navigate('/');
  };

  // ==========================================
  // 4. COMPONENT RENDER
  // ==========================================

  return (
    <div>
      {/* Global Navigation Header */}
      <nav className="navbar">
        <div className="nav-brand">PrimeTrade Task Manager</div>
        <div className="nav-user">
          <span className="user-email">Hello, {userEmail}</span>
          <button onClick={handleLogout} className="btn btn-logout">Logout</button>
        </div>
      </nav>

      <div className="container">
        {/* Task Creation Interface */}
        <div className="auth-card" style={{ maxWidth: '100%', marginBottom: '2rem', textAlign: 'left' }}>
          <h3>Add New Task</h3>
          <form onSubmit={handleAddTask} style={{ display: 'flex', gap: '1rem', flexWrap: 'wrap' }}>
            <div style={{ flex: 1 }}>
              <input value={title} onChange={(e) => setTitle(e.target.value)} placeholder="Task Title" required />
            </div>
            <div style={{ flex: 2 }}>
              <input value={description} onChange={(e) => setDescription(e.target.value)} placeholder="Task Description" />
            </div>
            <button type="submit" className="btn btn-primary" style={{ width: 'auto', marginTop: '8px' }}>Add</button>
          </form>
        </div>

        {/* Dynamic Task Grid */}
        <h3>Your Tasks</h3>
        <div className="task-grid">
          {tasks.map((task) => (
            <div key={task.id} className="task-card">
              {editingId === task.id ? (
                /* INLINE EDIT VIEW */
                <div style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
                  <input value={editTitle} onChange={(e) => setEditTitle(e.target.value)} style={{ margin: 0 }} />
                  <textarea value={editDesc} onChange={(e) => setEditDesc(e.target.value)} style={{ padding: '8px' }} />
                  <div style={{ display: 'flex', gap: '10px' }}>
                    <button onClick={() => handleUpdate(task.id)} className="btn btn-primary" style={{ padding: '5px 10px' }}>Save</button>
                    <button onClick={cancelEdit} className="btn" style={{ padding: '5px 10px', background: '#ccc' }}>Cancel</button>
                  </div>
                </div>
              ) : (
                /* STANDARD READ-ONLY VIEW */
                <>
                  <div>
                    <div className="task-title">{task.title}</div>
                    <div className="task-desc">{task.description || "No description provided."}</div>
                  </div>
                  <div style={{ display: 'flex', gap: '10px' }}>
                    <button onClick={() => startEdit(task)} className="btn" style={{ background: '#f3f4f6', color: '#4f46e5', border: '1px solid #4f46e5', padding: '5px 10px' }}>
                      Edit
                    </button>
                    <button onClick={() => handleDelete(task.id)} className="btn btn-danger">Delete</button>
                  </div>
                </>
              )}
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

export default Dashboard;