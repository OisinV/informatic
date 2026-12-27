
import sys
if sys.argv[0].endswith("__main__.py"):
    sys.argv[0] = "python -m libz.WorldManagement"
from . import _test as main
main()