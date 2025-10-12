import { Link, useLocation } from "react-router-dom";
import { Home, Layers, FileText, MessageSquare, Clock, TrendingUp, Users, Trophy, Video } from "lucide-react";

const navItems = [
	{ label: "Dashboard", icon: <Home className="w-5 h-5 mr-2" />, to: "/dashboard" },
	{ label: "Templates", icon: <Layers className="w-5 h-5 mr-2" />, to: "/templates" },
	{ label: "Generate", icon: <FileText className="w-5 h-5 mr-2" />, to: "/generate" },
	{ label: "Market Research", icon: <TrendingUp className="w-5 h-5 mr-2" />, to: "/market-research" },
	{ label: "Influencer Outreach", icon: <Users className="w-5 h-5 mr-2" />, to: "/influencer-outreach" },
	{ label: "Sponsorship", icon: <Trophy className="w-5 h-5 mr-2" />, to: "/sponsorship" },
	{ label: "Video Generator", icon: <Video className="w-5 h-5 mr-2" />, to: "/video-generator" },
	{ label: "Brand Voice", icon: <MessageSquare className="w-5 h-5 mr-2" />, to: "/brand-voice" },
	{ label: "History", icon: <Clock className="w-5 h-5 mr-2" />, to: "/history" },
];

const Sidebar = () => {
	const location = useLocation();

	return (
		<aside className="h-screen w-64 bg-white border-r flex flex-col">
			<div className="px-6 py-6 border-b">
				<span className="font-bold text-2xl">ContentAI</span>
			</div>
			<nav className="flex-1 px-6 py-8 space-y-2">
				{navItems.map((item) => (
					<Link
						key={item.label}
						to={item.to}
						className={`flex items-center px-4 py-3 rounded-lg transition-colors ${
							location.pathname === item.to
								? "bg-black text-white font-medium"
								: "text-gray-600 hover:bg-gray-100"
						}`}
					>
						{item.icon}
						{item.label}
					</Link>
				))}
			</nav>
		</aside>
	);
};

export default Sidebar;