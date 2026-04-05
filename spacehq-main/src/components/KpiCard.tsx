import GlassPanel from "./GlassPanel";

interface KpiCardProps {
  icon: string;
  value: string | number;
  label: string;
  delay?: number;
}

export default function KpiCard({ icon, value, label, delay = 0 }: KpiCardProps) {
  return (
    <GlassPanel hover delay={delay} className="flex flex-col items-center text-center min-w-[140px]">
      <span className="text-2xl mb-2">{icon}</span>
      <span className="kpi-value">{value}</span>
      <span className="kpi-label">{label}</span>
    </GlassPanel>
  );
}
