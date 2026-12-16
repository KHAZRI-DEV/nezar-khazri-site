set -e
S=/tmp/claude-0/-home-user/59287ce5-6387-52bb-8ba0-802708d0eb9f/scratchpad/site
cd /home/user/nezar-site && rm -rf en && python3 $S/build.py && python3 $S/en.py && python3 $S/post.py
