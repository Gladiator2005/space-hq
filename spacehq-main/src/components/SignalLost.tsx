export default function SignalLost({ message = "Signal Lost — Unable to reach mission data" }: { message?: string }) {
  return (
    <div className="signal-lost font-heading text-xl py-16">
      <p className="text-4xl mb-4">📡</p>
      <p>{message}</p>
      <p className="text-sm text-muted-foreground mt-2">Check your connection and retry</p>
    </div>
  );
}
