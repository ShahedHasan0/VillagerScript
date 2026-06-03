# VillagerScript

VillagerScript is a Minecraft-inspired esoteric programming language based on villager sounds such as `hmm`, `hrrm`, and `huh`.

Created for the **Art of Programming** course.

## Features

* Brainfuck-inspired memory model
* Villager-sound syntax
* Integer memory tape
* Input and output support
* Loop support
* Profession system

### Professions

| Profession  | Effect                   |
| ----------- | ------------------------ |
| `farmer`    | Normal mode (+1 / -1)    |
| `cleric`    | Blessed mode (+10 / -10) |
| `librarian` | ASCII output mode        |

## Commands

| Command | Description            |
| ------- | ---------------------- |
| `hmm`   | Increment current cell |
| `hrrm`  | Decrement current cell |
| `huh`   | Move pointer right     |
| `hrr`   | Move pointer left      |
| `hmmmm` | Output value           |
| `eh?`   | Input value            |
| `hrrmm` | Loop start             |
| `mmrrh` | Loop end               |

## Example

```txt
cleric
hmm
hmm
farmer
hmm
hmmmm
```

Output:

```txt
21
```

## Running

Run a VillagerScript program:

```powershell
py minecraftLang.py program.villager
```

Example:

```powershell
py minecraftLang.py examples/test.villager
```

## Project Structure

```txt
VillagerScript/
│
├── minecraftLang.py
├── README.md
├── VillagerScript.pptx
└── examples/
```

## Inspiration

Minecraft villagers communicate through sounds like:

```txt
Hmm...
Hrrm...
Huh?
```

VillagerScript transforms these sounds into executable programming instructions, combining gaming culture, software engineering, and artistic language design.
