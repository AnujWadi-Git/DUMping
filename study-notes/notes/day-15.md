> **Why this is on your resume:** Clippy (Swift clipboard app with on-device LLM search) and Apara (Direct3D 12 → Metal graphics layer). This is the hardest day. Aim for **a clear overview and honest answers**, not expert depth.

## 1. Swift in 10 minutes

```swift
let name = "Clippy"            // let = constant
var count = 0                  // var = variable
let note: String? = nil        // String? is an OPTIONAL: a String or nil
```

**Optionals** are Swift's way of making "might be missing" explicit. Unwrap them safely:

```swift
if let text = note { print(text) }          // run only if non-nil
guard let text = note else { return }        // exit early if nil; text usable below
let display = note ?? "empty"                // default value
// note! force-unwraps and CRASHES if nil. Avoid it.
```

- **Struct vs class:** structs are **value types** (copied on assignment), classes are **reference types** (shared). Prefer structs by default.
- **Enums** can carry data. **Protocols** are like interfaces. **Closures** are like lambdas.
- **async/await** works like in JavaScript or Python.

**SwiftUI** is declarative (like React): describe the UI as a function of state.

```swift
struct ClipRow: View {
    let clip: Clip
    var body: some View { Text(clip.text).lineLimit(2) }
}

struct ContentView: View {
    @State private var query = ""              // @State: local state that re-renders the view
    var body: some View {
        List(store.clips.filter { query.isEmpty || $0.text.contains(query) }) { ClipRow(clip: $0) }
            .searchable(text: $query)           // $query = a two-way binding
    }
}
```

The React parallels: `@State` ≈ `useState`, `View` ≈ component, `body` ≈ render.

## 2. Watching the clipboard on macOS

`NSPasteboard.general` holds the clipboard. There is **no event** when it changes, so apps **poll** its `changeCount` (an integer that increments on every change).

```swift
import AppKit

final class ClipboardWatcher {
    private var lastCount = NSPasteboard.general.changeCount
    private var timer: Timer?

    func start() {
        timer = Timer.scheduledTimer(withTimeInterval: 0.5, repeats: true) { [weak self] _ in
            guard let self else { return }
            let pb = NSPasteboard.general
            guard pb.changeCount != self.lastCount else { return }   // nothing new
            self.lastCount = pb.changeCount
            if let text = pb.string(forType: .string), !looksSecret(text) {   // guardrail from Day 13
                store.add(Clip(text: text, date: Date()))
            }
        }
    }
}

func purgeOld() {                                   // 24-hour history
    let cutoff = Date().addingTimeInterval(-24 * 3600)
    store.clips.removeAll { $0.date < cutoff }
}
```

- **Menu bar app:** SwiftUI's `MenuBarExtra` (macOS 13+) puts your app in the menu bar.
- **Persistence:** SwiftData (or Core Data, or a JSON file) so history survives restarts. Run `purgeOld()` on launch and on a timer.
- Password managers mark copied secrets with special pasteboard types (for example `org.nspasteboard.ConcealedType`). Check `pb.types` and skip them.

## 3. On-device LLMs and embeddings

**"On-device"** = the model runs on the user's Mac, so clipboard text never leaves the machine. For a clipboard manager that is the right call for **privacy**, and it works **offline** with no per-call cost.

**What you give up:** smaller models are less capable than cloud models; they use RAM and battery; and the first load is slow.

Key concepts:
- **Model size:** a 3-billion-parameter model at 16-bit is ~6 GB. **Quantization** (storing weights in 8 or 4 bits) shrinks it to roughly 1.5–3 GB with a small quality drop.
- **Frameworks:** **Core ML** (Apple's runtime), **MLX** (Apple's array framework for Apple Silicon, uses **unified memory** shared by CPU and GPU), **llama.cpp** (portable, runs quantized models).
- **For search you mostly need embeddings, not a chat model.** Embedding models are small (tens to hundreds of MB). Apple's `NaturalLanguage` framework also offers built-in sentence embeddings.

**How your search works:** when a clip is saved, compute its embedding and store it. When the user searches, embed the query and rank clips by **cosine similarity** (same math as Day 12). "that postgres connection thing" can find a clip containing a connection string, even without matching words.

## 4. GPU graphics and translation layers (Apara)

**What a GPU does for games:** your program sends **draw commands** and **shaders** (small programs that run on the GPU for every vertex and every pixel). The pipeline: vertices → **vertex shader** → rasterization (triangles → pixels) → **fragment/pixel shader** → framebuffer → screen.

**The problem Apara solves:** Windows games call **Direct3D 12 (D3D12)**. Macs only have **Metal**. Different APIs, different shader languages, different CPU (x86 vs Apple's ARM).

A **translation layer** intercepts the game's D3D12 calls and re-issues the equivalent Metal calls, plus translates shaders. Pieces of a typical stack:

| Layer | Job |
|---|---|
| **Wine** | Runs Windows programs on non-Windows systems by translating Windows system calls |
| **Rosetta 2** | Translates x86-64 machine code to Apple Silicon (ARM) code |
| **D3D12 → Metal layer** (what Apara's graphics layer does; Apple's Game Porting Toolkit calls its version D3DMetal) | Translates graphics calls |
| **Shader converter** | **HLSL** (D3D shaders) → DXIL bytecode → **Metal Shading Language** / Metal IR |

Related open-source projects worth knowing by name: **DXVK** (D3D9–11 → Vulkan), **VKD3D-Proton** (D3D12 → Vulkan), **MoltenVK** (Vulkan → Metal).

### D3D12 concepts and their Metal counterparts

| D3D12 | Metal (roughly) |
|---|---|
| Command queue / command list | `MTLCommandQueue` / `MTLCommandBuffer` + encoders |
| Pipeline State Object (PSO) | `MTLRenderPipelineState` / `MTLComputePipelineState` |
| Root signature + descriptor heaps | Argument buffers / bound buffers and textures |
| **Resource barriers** (you manually tell the GPU when a resource changes use) | Metal tracks hazards automatically for most resources; you need fences/barriers only in specific cases |
| HLSL shaders | MSL shaders |
| Fences (CPU/GPU sync) | `MTLSharedEvent` / command buffer completion handlers |

**Where performance gets lost:** translating state and resource bindings at runtime, **shader compilation stalls** (compile on first use causes stutters, so pre-compile and cache), memory-model differences, and CPU translation overhead.

## 5. Be honest about your contribution

Your resume says "with help from Claude Code" / "using Claude Code." That's good because it's honest. Prepare a straight answer to:

- *What parts did you write or debug yourself?* (Be specific: which feature, which bug.)
- *How did you find a rendering bug?* (frame capture, comparing with reference output, logging)
- *What would break if you removed Claude Code from the project?* (You should be able to explain every module.)

If you can't explain a part, say "I used AI help for that and here's how I verified it", then **go learn that part**.

## Interview traps

- Force-unwrapping optionals (`!`) in production code.
- Saying the clipboard "notifies" you. It doesn't, so you poll `changeCount`.
- Claiming deep graphics expertise you don't have. A clear, honest overview earns more trust.
- Treating on-device as strictly better. It's a trade-off.

## Check yourself

<details><summary>What is an optional and how do you unwrap one safely?</summary>

A type that is either a value or `nil`. Use `if let`, `guard let` or `??` instead of force-unwrapping.
</details>

<details><summary>How do you watch the clipboard on macOS?</summary>

Poll `NSPasteboard.general.changeCount` on a short timer, since there's no change notification, then read the new content when it changes.
</details>

<details><summary>Why on-device for a clipboard manager, and what did you give up?</summary>

Privacy (data never leaves the Mac), offline use, no API cost. You give up the larger capability of cloud models and use local memory and battery.
</details>

<details><summary>What does a D3D12-to-Metal layer translate?</summary>

Graphics API calls (command lists, pipeline state, resource bindings, synchronization) and shaders (HLSL to Metal Shading Language).
</details>

<details><summary>Name one D3D12 concept with no one-to-one Metal equivalent.</summary>

Explicit resource barriers (Metal tracks most hazards for you), or root signatures versus Metal's argument buffers.
</details>

## Build today (hand-written, AI off)

1. In Xcode, create a macOS menu bar app that polls `changeCount` every 0.5 s, prints new clipboard text, skips anything `looksSecret`, and removes entries older than 24 hours.
2. Using the sentence-embedding approach, embed 20 sample clips (Python is fine for the experiment) and test a search query by cosine similarity.
3. Read an overview of how a D3D call becomes a Metal call (Apple's Game Porting Toolkit docs, or the DXVK README for the idea), then write a half-page in your own words describing the path of one draw call. Practise saying it aloud.
