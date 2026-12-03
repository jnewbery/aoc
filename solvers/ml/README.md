Ocaml solvers for advent of code puzzles.

## Building

To build the solutions, run:

```sh
./build.sh
```

### Requirements

- [Ocaml](https://ocaml.org/), [Opam](https://opam.ocaml.org/) and [Dune](https://dune.build/)
  - `brew install ocaml opam dune` on macOS
  - opam must be initialized:
    ```sh
    opam init
    eval $(opam env)
    ```
- [`ppx_blob`](https://opam.ocaml.org/packages/ppx_blob/)
  - `opam install ppx_blob`

Cargo will install other dependencies as needed.

## Execution

To run a solver for a particular day, run:

```sh
./run.sh <YYYYDDP>
```

To see all options, pass `-h` as an argument:

```sh
./run.sh -h
```
