import { useAuth } from '../context/AuthContext'
import Sidebar from './Sidebar'
import Navbar from './Navbar'

const DashboardLayout = ({ children }) => {
  const { user, logout } = useAuth()

  return (
    <div className="flex min-h-screen">
      <Sidebar />
      <div className="flex-1 flex flex-col">
        <Navbar />
        <main className="flex-1 bg-gray-50">
          <div className="max-w-6xl mx-auto px-12 py-12">
            {children}
          </div>
        </main>
      </div>
    </div>
  )
}

export default DashboardLayout
