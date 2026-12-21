# DYNAPYT: DO NOT INSTRUMENT


from dynapyt.runtime import RuntimeEngine
_rt = RuntimeEngine()

_dynapyt_ast_ = "/home/raulasc/code-workspace/test-suite-analizer/benchmarks/independent/target_instrumented.py" + ".orig"
try:
    def classify(x, y):
        if _rt._enter_if_(_dynapyt_ast_, 1, x > 0):
            a = 1
        else:
            a = 0

        if _rt._enter_if_(_dynapyt_ast_, 2, y > 0):
            b = 1
        else:
            b = 0

        return a + b
except Exception as _dynapyt_exception_:
    _rt._catch_(_dynapyt_exception_)
