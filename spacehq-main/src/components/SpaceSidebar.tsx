import { NavLink, useLocation } from "react-router-dom";
import { motion } from "framer-motion";
import { cn } from "@/lib/utils";

const navItems = [
  { path: "/", icon: "🏠", label: "Mission Overview" },
  { path: "/apod", icon: "📸", label: "Astronomy POTD" },
  { path: "/neo", icon: "☄️", label: "Near Earth Objects" },
  { path: "/spacex", icon: "🚀", label: "SpaceX Tracker" },
  { path: "/bharat", icon: "🇮🇳", label: "Bharat & Global" },
  { path: "/assistant", icon: "🤖", label: "Zero-G AI" },
];

export default function SpaceSidebar() {
  const location = useLocation();

  return (
    <aside className="hidden md:flex flex-col w-64 min-h-screen glass-panel rounded-none border-r border-border/30 p-4 z-10">
      <div className="mb-8 px-2">
        <h1 className="text-xl font-heading font-bold gradient-text">🛸 Space HQ</h1>
        <p className="text-xs text-muted-foreground mt-1">Mission Control Dashboard</p>
      </div>
      <nav className="flex flex-col gap-1 flex-1">
        {navItems.map((item, i) => (
          <motion.div
            key={item.path}
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: i * 0.08, duration: 0.4, ease: [0.34, 1.56, 0.64, 1] }}
          >
            <NavLink
              to={item.path}
              end={item.path === "/"}
              className={({ isActive }) =>
                cn(
                  "flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium transition-all duration-200",
                  isActive
                    ? "glass-panel border-primary/30 text-primary-foreground shadow-[var(--glow-primary)]"
                    : "text-muted-foreground hover:text-foreground hover:bg-muted/30"
                )
              }
            >
              <span className="text-lg">{item.icon}</span>
              <span>{item.label}</span>
            </NavLink>
          </motion.div>
        ))}
      </nav>
    </aside>
  );
}

export function MobileNav() {
  return (
    <nav className="md:hidden fixed bottom-0 left-0 right-0 z-50 glass-panel rounded-none border-t border-border/30 flex justify-around py-2">
      {navItems.map((item) => (
        <NavLink
          key={item.path}
          to={item.path}
          end={item.path === "/"}
          className={({ isActive }) =>
            cn(
              "flex flex-col items-center gap-0.5 text-[10px] px-2 py-1 rounded-md transition-colors",
              isActive ? "text-primary" : "text-muted-foreground"
            )
          }
        >
          <span className="text-lg">{item.icon}</span>
          <span>{item.label}</span>
        </NavLink>
      ))}
    </nav>
  );
}
