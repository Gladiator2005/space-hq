import { useQuery } from "@tanstack/react-query";

const NASA_KEY = "DEMO_KEY";

async function fetchJson(url: string) {
  const res = await fetch(url);
  if (!res.ok) throw new Error(`${res.status}`);
  return res.json();
}

export function useApod(date?: string) {
  const d = date || new Date().toISOString().split("T")[0];
  return useQuery({
    queryKey: ["apod", d],
    queryFn: () => fetchJson(`https://api.nasa.gov/planetary/apod?api_key=${NASA_KEY}&date=${d}`),
    staleTime: 24 * 60 * 60 * 1000,
    retry: 1,
  });
}

export function useNeo(start: string, end: string) {
  return useQuery({
    queryKey: ["neo", start, end],
    queryFn: () => fetchJson(`https://api.nasa.gov/neo/rest/v1/feed?start_date=${start}&end_date=${end}&api_key=${NASA_KEY}`),
    staleTime: 30 * 60 * 1000,
    enabled: !!start && !!end,
    retry: 1,
  });
}

export function useSpacexUpcoming() {
  return useQuery({
    queryKey: ["spacex-upcoming"],
    queryFn: () => fetchJson("https://api.spacexdata.com/v4/launches/upcoming"),
    staleTime: 30 * 60 * 1000,
  });
}

export function useSpacexPast() {
  return useQuery({
    queryKey: ["spacex-past"],
    queryFn: () => fetchJson("https://api.spacexdata.com/v4/launches/past"),
    staleTime: 30 * 60 * 1000,
  });
}

export function useSpacexRockets() {
  return useQuery({
    queryKey: ["spacex-rockets"],
    queryFn: () => fetchJson("https://api.spacexdata.com/v4/rockets"),
    staleTime: 60 * 60 * 1000,
  });
}

export function useIsroLaunches() {
  return useQuery({
    queryKey: ["isro"],
    queryFn: () => fetchJson("https://ll.thespacedevs.com/2.2.0/launch/?lsp__id=31&limit=10&mode=detailed"),
    staleTime: 60 * 60 * 1000,
    retry: 1,
  });
}

export function useGlobalLaunches() {
  return useQuery({
    queryKey: ["global-upcoming"],
    queryFn: () => fetchJson("https://ll.thespacedevs.com/2.2.0/launch/upcoming/?limit=8&mode=detailed"),
    staleTime: 60 * 60 * 1000,
    retry: 1,
  });
}
