
import json
import os
from dynapyt.analyses.BaseAnalysis import BaseAnalysis

class BranchAnalysis( BaseAnalysis ):

    def begin_execution( self ):
        self.trace = []

    def enter_control_flow( self, dyn_ast, iid, cond_value ):
        event = (str(dyn_ast), iid, bool(cond_value))
        self.trace.append( event )

    def end_execution( self ):
        print( "Execution trace: ", self.trace )

        output = os.environ.get("TRACE_OUTPUT", "trace.json")

        with open(output, "w") as file:
            json.dump(self.trace, file, indent=4)