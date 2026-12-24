cd "$(dirname "$0")"
{ echo "import os; os.environ.setdefault('AND', '$PWD/')"; cat ac.py world.py shots.py; echo "run(sys.argv[sys.argv.index('--') + 2] if len(ARGV) > 1 else D + 'st/v0')"; } > build.py
