run:
  @just _run "$(ls src/day*.py | grep -o '[0-9]\+' | sort -n | tail -n 1)"

_run DAY:
  @python src/runner.py {{ DAY }}

test:
  @just _test "$(ls src/day*.py | grep -o '[0-9]\+' | sort -n | tail -n 1)"

_test DAY:
  @pytest src/day{{ DAY }}.py

run-all:
  @ls src/day*.py | grep -o '[0-9]\+' | sort -n | xargs -I {} just _run {}

runo:
  @just _runo "$(ls src/day*.py | grep -o '[0-9]\+' | sort -n | tail -n 1)"

_runo DAY:
  @mkdir -p targets
  @odin build srco/day{{ DAY }}.odin -file -o:speed -out:targets/day{{ DAY }}
  @./targets/day{{ DAY }} < inputs/day{{ DAY }}.txt

testo:
  @just _testo "$(ls src/day*.py | grep -o '[0-9]\+' | sort -n | tail -n 1)"

_testo DAY:
  @odin test srco/day{{ DAY }}.odin -file

run_all:
  @python src/all.py

fmt:
  @ruff format src
  @ruff check --fix src
