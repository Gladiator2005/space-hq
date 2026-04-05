import { useState, useMemo } from "react";
import { useNeo } from "@/hooks/useSpaceApi";
import KpiCard from "@/components/KpiCard";
import GlassPanel from "@/components/GlassPanel";
import SignalLost from "@/components/SignalLost";
import { ScatterChart, Scatter, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from "recharts";

const chartTooltipStyle = { backgroundColor: "rgba(15,12,41,0.9)", border: "1px solid rgba(255,255,255,0.1)", borderRadius: 12, color: "#e0e0ff" };

export default function NeoPage() {
  const today = new Date().toISOString().split("T")[0];
  const weekAgo = new Date(Date.now() - 6 * 86400000).toISOString().split("T")[0];
  const [start, setStart] = useState(weekAgo);
  const [end, setEnd] = useState(today);
  const { data, isLoading, isError } = useNeo(start, end);

  const allNeos = useMemo(() => {
    if (!data?.near_earth_objects) return [];
    return Object.values(data.near_earth_objects).flat() as any[];
  }, [data]);

  const hazardous = allNeos.filter((n: any) => n.is_potentially_hazardous_asteroid);
  const closestKm = allNeos.length
    ? Math.min(...allNeos.map((n: any) => parseFloat(n.close_approach_data?.[0]?.miss_distance?.kilometers || "1e12")))
    : null;
  const largest = allNeos.length
    ? Math.max(...allNeos.map((n: any) => parseFloat(n.estimated_diameter?.meters?.estimated_diameter_max || "0")))
    : null;

  const closeApproach = closestKm !== null && closestKm < 1000000;

  const scatterData = allNeos.map((n: any) => ({
    distance: parseFloat(n.close_approach_data?.[0]?.miss_distance?.kilometers || "0") / 1e6,
    diameter: parseFloat(n.estimated_diameter?.meters?.estimated_diameter_max || "10"),
    hazardous: n.is_potentially_hazardous_asteroid,
    name: n.name,
  }));

  const [sortKey, setSortKey] = useState<string>("name");
  const [sortDir, setSortDir] = useState<1 | -1>(1);
  const sortedNeos = useMemo(() => {
    return [...allNeos].sort((a: any, b: any) => {
      if (sortKey === "name") return a.name.localeCompare(b.name) * sortDir;
      if (sortKey === "diameter") return (parseFloat(a.estimated_diameter?.meters?.estimated_diameter_max || "0") - parseFloat(b.estimated_diameter?.meters?.estimated_diameter_max || "0")) * sortDir;
      if (sortKey === "distance") return (parseFloat(a.close_approach_data?.[0]?.miss_distance?.kilometers || "0") - parseFloat(b.close_approach_data?.[0]?.miss_distance?.kilometers || "0")) * sortDir;
      return 0;
    });
  }, [allNeos, sortKey, sortDir]);

  const handleSort = (key: string) => {
    if (sortKey === key) setSortDir(d => (d === 1 ? -1 : 1));
    else { setSortKey(key); setSortDir(1); }
  };

  if (isError) return <SignalLost />;

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-heading font-bold gradient-text">Near Earth Objects</h1>

      <div className="flex items-center gap-4 flex-wrap">
        <label className="text-sm text-muted-foreground">Start</label>
        <input type="date" value={start} onChange={e => setStart(e.target.value)}
          className="glass-panel px-3 py-2 text-sm text-foreground bg-transparent rounded-lg focus:outline-none focus:ring-2 focus:ring-primary/50" />
        <label className="text-sm text-muted-foreground">End</label>
        <input type="date" value={end} onChange={e => setEnd(e.target.value)}
          className="glass-panel px-3 py-2 text-sm text-foreground bg-transparent rounded-lg focus:outline-none focus:ring-2 focus:ring-primary/50" />
      </div>

      {closeApproach && (
        <div className="alert-pulse glass-panel border-warning/40 p-4 text-warning text-sm font-medium">
          ⚠️ Close Approach Alert — Object within 1,000,000 km detected!
        </div>
      )}

      {isLoading && <p className="text-muted-foreground animate-pulse">Scanning asteroid belt...</p>}

      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
        <KpiCard icon="☄️" value={allNeos.length} label="Total Objects" />
        <KpiCard icon="⚠️" value={hazardous.length} label="Hazardous" delay={0.05} />
        <KpiCard icon="📏" value={closestKm ? `${(closestKm / 1e6).toFixed(2)}M km` : "—"} label="Closest Approach" delay={0.1} />
        <KpiCard icon="🔭" value={largest ? `${largest.toFixed(0)}m` : "—"} label="Largest Diameter" delay={0.15} />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
        <GlassPanel delay={0.2}>
          <h3 className="text-sm font-heading font-semibold text-muted-foreground mb-3">Miss Distance vs Diameter</h3>
          <ResponsiveContainer width="100%" height={280}>
            <ScatterChart>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" />
              <XAxis type="number" dataKey="distance" name="Distance (M km)" tick={{ fill: "#8888aa", fontSize: 10 }} />
              <YAxis type="number" dataKey="diameter" name="Diameter (m)" tick={{ fill: "#8888aa", fontSize: 10 }} />
              <Tooltip contentStyle={chartTooltipStyle} />
              <Scatter data={scatterData.filter(d => !d.hazardous)} fill="#667eea" opacity={0.6} />
              <Scatter data={scatterData.filter(d => d.hazardous)} fill="#ff6b6b" opacity={0.9} />
            </ScatterChart>
          </ResponsiveContainer>
        </GlassPanel>

        <GlassPanel delay={0.25}>
          <h3 className="text-sm font-heading font-semibold text-muted-foreground mb-3">Object Catalog</h3>
          <div className="overflow-x-auto max-h-[280px] overflow-y-auto scrollbar-custom">
            <table className="w-full text-xs">
              <thead className="sticky top-0 bg-card/80 backdrop-blur">
                <tr className="text-muted-foreground border-b border-border/30">
                  <th className="text-left py-2 cursor-pointer" onClick={() => handleSort("name")}>Name {sortKey === "name" && (sortDir === 1 ? "↑" : "↓")}</th>
                  <th className="text-left py-2 cursor-pointer" onClick={() => handleSort("diameter")}>Diameter {sortKey === "diameter" && (sortDir === 1 ? "↑" : "↓")}</th>
                  <th className="text-left py-2 cursor-pointer" onClick={() => handleSort("distance")}>Distance {sortKey === "distance" && (sortDir === 1 ? "↑" : "↓")}</th>
                  <th className="text-left py-2">Hazard</th>
                </tr>
              </thead>
              <tbody>
                {sortedNeos.slice(0, 30).map((n: any) => (
                  <tr key={n.id} className="border-b border-border/10">
                    <td className="py-1.5 text-foreground">{n.name}</td>
                    <td className="py-1.5 text-muted-foreground">{parseFloat(n.estimated_diameter?.meters?.estimated_diameter_max || "0").toFixed(0)}m</td>
                    <td className="py-1.5 text-muted-foreground">{(parseFloat(n.close_approach_data?.[0]?.miss_distance?.kilometers || "0") / 1e6).toFixed(2)}M km</td>
                    <td className="py-1.5">{n.is_potentially_hazardous_asteroid ? "🔴" : "🟢"}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </GlassPanel>
      </div>
    </div>
  );
}
