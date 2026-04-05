import { Outlet } from "react-router-dom";
import SpaceSidebar, { MobileNav } from "./SpaceSidebar";
import Starfield from "./Starfield";

export default function DashboardLayout() {
  return (
    <>
      <Starfield />
      <div className="flex min-h-screen w-full relative z-10">
        <SpaceSidebar />
        <main className="flex-1 overflow-y-auto scrollbar-custom p-4 md:p-8 pb-24 md:pb-8">
          <Outlet />
        </main>
      </div>
      <MobileNav />
    </>
  );
}
