> **Why this is on your resume:** "Reusable UI components so listeners can browse events," "React frontend," and "the Capacitor app." You'll be asked how React works and why you chose Capacitor.

## 1. React: the one idea

**UI = a function of state.** You describe what the screen should look like for the current data. When the data changes, React re-runs your function and updates only what changed.

```tsx
type Event = { id: number; title: string; city: string };

function EventCard({ event }: { event: Event }) {          // props come IN
  return (
    <li className="card">
      <h3>{event.title}</h3>
      <p>{event.city}</p>
    </li>
  );
}

function EventList({ events }: { events: Event[] }) {
  const [query, setQuery] = useState("");                  // state lives HERE
  const shown = events.filter(e =>
    e.title.toLowerCase().includes(query.toLowerCase())
  );
  return (
    <>
      <input value={query} onChange={e => setQuery(e.target.value)} />
      <ul>
        {shown.map(e => <EventCard key={e.id} event={e} />)}
      </ul>
    </>
  );
}
```

### The vocabulary

- **Component:** a function that returns UI.
- **Props:** inputs from the parent. Read-only.
- **State:** data owned by a component that can change. Changing it triggers a **re-render**.
- **Re-render:** React calls your function again. It is **not** a full page reload.
- **`key`:** a stable unique ID on list items so React can match old and new items. Use the database ID, not the array index.

### What triggers a re-render?

1. The component's own **state** changes.
2. Its **parent** re-renders (children re-render by default).
3. A **context** value it uses changes.

### Hooks and their rules

Hooks are functions starting with `use`. Two rules: call them **at the top level** (not in `if`/loops) and **only inside components or other hooks**.

- `useState(initial)`: local state.
- `useEffect(fn, deps)`: run **side effects** (fetching, subscriptions) after render. It reruns when anything in `deps` changes. `[]` = once on mount. Return a function to clean up.
- `useMemo` / `useCallback`: cache a value or function between renders. Use only when you measured a problem.
- `useContext`: read shared data (current user, theme) without passing props through every level.

```tsx
function useEvents() {                     // a CUSTOM hook: reusable logic
  const [events, setEvents] = useState<Event[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let cancelled = false;                 // avoid setting state after unmount
    fetch("/api/events")
      .then(r => r.json())
      .then(data => { if (!cancelled) { setEvents(data); setLoading(false); } });
    return () => { cancelled = true; };    // cleanup
  }, []);

  return { events, loading };
}
```

### What makes a component "reusable"?

- It gets everything through **props** (no hard-coded data or URLs inside).
- It does **one job** (`EventCard` shows an event, it doesn't fetch events).
- It supports **composition** (accepts `children`, or small props for variations).
- It looks right on any screen width.

**Lifting state up:** if two siblings need the same data, move the state to their common parent and pass it down.

## 2. Responsive CSS in 60 seconds

- **Mobile-first:** write styles for small screens, then add `@media (min-width: 768px) { ... }` for bigger ones.
- **Flexbox** = one direction (a row or a column). **Grid** = two directions (rows and columns together).
- Always set `<meta name="viewport" content="width=device-width, initial-scale=1">`.

```css
.cards { display: grid; gap: 16px; grid-template-columns: 1fr; }
@media (min-width: 768px) { .cards { grid-template-columns: repeat(3, 1fr); } }
```

## 3. Capacitor: a web app inside a native app

**What it is:** Capacitor wraps your built web app (HTML/CSS/JS) in a native iOS or Android shell that shows it in a **WebView**. Native features (camera, push notifications, filesystem) are reached through **plugins** that bridge JavaScript to native code.

The workflow:

```bash
npm run build          # build the web app into /dist
npx cap sync           # copy it into the native projects + update plugins
npx cap open ios       # open Xcode (or: cap open android)
```

**Why it fits Mello FM:** one React + TypeScript codebase serves the website and the mobile app, and both call the same Supabase backend.

### Capacitor vs React Native

| | Capacitor | React Native |
|---|---|---|
| What renders | Your web UI in a WebView | Real native UI components |
| Reuse existing web app | Almost fully | Rewrite UI layer |
| Native feel and performance | Good for content apps, weaker for heavy animation | Better |
| Best when | You already have a web app and want it in the stores | You want a truly native-feeling app |

## Interview traps

- "Is the virtual DOM faster than the real DOM?" Not exactly. It lets React work out the *minimum* changes, which is what keeps updates predictable.
- Don't put `useEffect` around everything. If you can compute something during render from props/state, just compute it.
- Using array **index** as `key` breaks when the list reorders or filters.

## Check yourself

<details><summary>What triggers a re-render?</summary>

State change in the component, a parent re-render, or a changed context value.
</details>

<details><summary>What's the difference between props and state?</summary>

Props are passed in from the parent and read-only. State is owned by the component and changing it re-renders.
</details>

<details><summary>What does the dependency array in <code>useEffect</code> do?</summary>

It lists the values the effect uses. React reruns the effect only when one of them changes. Empty array means run once after the first render.
</details>

<details><summary>Why Capacitor over React Native for your app?</summary>

The website already existed in React/TypeScript, so Capacitor let one codebase ship to web and app, sharing components and the Supabase integration. React Native would have meant rebuilding the UI.
</details>

## Build today (hand-written, AI off)

An events browser: fetch a list (use a hard-coded JSON array if you like), a search box, a city filter, a reusable `EventCard`, and a loading state, in a custom `useEvents` hook. Make it work at 360px and 1200px wide. If you have time, add Capacitor (`npm i @capacitor/core @capacitor/cli`, `npx cap init`, `npx cap add ios`) and run it in a simulator.
