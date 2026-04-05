import { useState } from "react";
import { useApod } from "@/hooks/useSpaceApi";
import GlassPanel from "@/components/GlassPanel";
import SignalLost from "@/components/SignalLost";

export default function ApodPage() {
  const [date, setDate] = useState(new Date().toISOString().split("T")[0]);
  const { data, isLoading, isError, error } = useApod(date);

  const is429 = (error as any)?.message === "429";

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-heading font-bold gradient-text">Astronomy Picture of the Day</h1>

      <div className="flex items-center gap-4">
        <input
          type="date"
          value={date}
          min="1995-06-16"
          max={new Date().toISOString().split("T")[0]}
          onChange={(e) => setDate(e.target.value)}
          className="glass-panel px-4 py-2 text-sm text-foreground bg-transparent rounded-lg border-border/30 focus:outline-none focus:ring-2 focus:ring-primary/50"
        />
      </div>

      {is429 && (
        <GlassPanel className="border-warning/30">
          <p className="text-warning text-sm">
            ⚠️ NASA API rate limit reached. Visit{" "}
            <a href="https://apod.nasa.gov/apod/astropix.html" target="_blank" rel="noopener" className="underline">apod.nasa.gov</a>{" "}
            for today's image.
          </p>
        </GlassPanel>
      )}

      {isError && !is429 && <SignalLost />}
      {isLoading && <p className="text-muted-foreground animate-pulse">Fetching cosmic imagery...</p>}

      {data && (
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <GlassPanel className="lg:col-span-2 p-0 overflow-hidden">
            {data.media_type === "image" ? (
              <img src={data.hdurl || data.url} alt={data.title} className="w-full h-auto max-h-[600px] object-contain" />
            ) : (
              <iframe src={data.url} title={data.title} className="w-full h-[400px]" allowFullScreen />
            )}
          </GlassPanel>
          <GlassPanel>
            <h2 className="text-xl font-heading font-bold text-foreground mb-2">{data.title}</h2>
            <p className="text-xs text-muted-foreground mb-4">{data.date} {data.copyright && `· © ${data.copyright}`}</p>
            <p className="text-sm text-foreground/80 leading-relaxed mb-4">{data.explanation}</p>
            {data.hdurl && (
              <a href={data.hdurl} target="_blank" rel="noopener"
                className="inline-block glass-panel px-4 py-2 text-xs font-medium text-primary hover:text-primary-foreground hover:bg-primary/20 transition-colors">
                Full Resolution →
              </a>
            )}
          </GlassPanel>
        </div>
      )}
    </div>
  );
}
