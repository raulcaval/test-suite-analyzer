# DYNAPYT: DO NOT INSTRUMENT


from dynapyt.runtime import RuntimeEngine
_rt = RuntimeEngine()

_dynapyt_ast_ = "/home/raulasc/code-workspace/test-suite-analizer/example_instrumented.py" + ".orig"
try:
    def classify(x):
        if _rt._enter_if_(_dynapyt_ast_, 1, x > 0):
            return "positive"
        else:
            return "non-positive"
except Exception as _dynapyt_exception_:
    _rt._catch_(_dynapyt_exception_)

