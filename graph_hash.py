from typing import List,Tuple

class GrafHash:
    def __init__(self, ln: List[int]=None, lv: List[Tuple[int, int]]=None, lp: List[int] = None):
        ln=ln or []
        self._nodes = set(ln)
        self._out = {n:{} for n in ln}
        self._numNodes = len(self._out)
        self._numEdges = 0
        lv = lv or []
        if not lp :
            self._ponderat=False
            for tuple in lv:
                self.insert_edge(tuple[0],tuple[1])
        else:
            self._ponderat=True
            for v, p in zip(lv,lp):
                self.insert_edge(v[0],v[1],p)

    def insert_edge(self,v1,v2,p=1):
        if v1 in self._nodes and v2 in self._nodes:
            if v2 not in self._out[v1]:
                self._numEdges+=1
            self._out[v1][v2]=p
            self._out[v2][v1]=p
        
       

    def insert_vertex(self, v):
        if v not in self._nodes:
            self._nodes.add(v)
            self._out[v]={}
            self._numNodes +=1

    def remove_edge(self, n1, n2) -> None:
        if n1 in self._out and n2 in self._out[n1]:
            del self._out[n1][n2]
            if n1 != n2:
                del self._out[n2][n1]
            self._numEdges-=1

    def remove_vertex(self, x) -> None:
        if x in self._nodes:
            for vei in self._out[x]:
                if vei!=x:
                    del self._out[vei][x]
            self._numEdges -=len(self._out[x])
            del self._out[x]
            self._nodes.remove(x)
            self._numNodes-=1

    def has_edge(self, n1, n2) -> bool:
        if n1 in self._out and n2 in self._out[n1]:
            return True
        else:
            return False

    def weight(self, n1, n2):
        if n1 in self._out and n2 in self._out[n1]:
            return self._out[n1][n2]
        else: 
            return None

    def degree(self, x) -> int:
        return len(self._out[x])

    def num_vertices(self) -> int:
        return self._numNodes

    def num_edges(self) -> int:
        return self._numEdges

    def vertices(self):
        return self._nodes.__iter__()

    def edges(self, x):
        return self._out[x].__iter__()

g = GrafHash(["Sants Est.", "Pl. Sants", "Hostafr."],
             [["Sants Est.", "Pl. Sants"], ["Pl. Sants", "Hostafr."]],
             [1585, 511])
print(g.has_edge("Pl. Sants", "Sants Est.") ,  # retorna True
g.weight("Sants Est.", "Pl. Sants")  ,   # retorna 1585
g.degree("Pl. Sants")            ,       # retorna 2

g.insert_vertex("Esp."),
g.insert_edge("Hostafr.", "Esp.") ,      # sense pes: pes 1
g.weight("Esp.", "Hostafr.") ,           # retorna 1
g.num_edges()         ,                  # retorna 3
sorted(g.edges("Hostafr."))  ,           # retorna ['Esp.', 'Pl. Sants']

g.remove_vertex("Pl. Sants"),
g.has_edge("Sants Est.", "Pl. Sants") ,  # retorna False
g.num_edges()      ,                     # retorna 1
g.degree("Sants Est.")  ,                # retorna 0
sorted(g.vertices()) )