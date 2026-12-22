% ---- Graph ----
edge(a, b).
edge(a, c).
edge(b, d).
edge(b, e).
edge(c, f).
edge(e, g).

% bfs(Start, Goal, Path): explore level by level using a queue of paths
bfs(Start, Goal, Path) :-
    bfs_queue([[Start]], Goal, RevPath),
    reverse(RevPath, Path).

bfs_queue([[Goal|Rest]|_], Goal, [Goal|Rest]) :- !.
bfs_queue([[Node|Rest]|Queue], Goal, Path) :-
    findall([Next, Node|Rest],
            ( edge(Node, Next), \+ memberchk(Next, [Node|Rest]) ),
            Children),
    append(Queue, Children, NewQueue),     % FIFO: children go to the back
    bfs_queue(NewQueue, Goal, Path).

% ?- bfs(a, g, Path).    Path = [a,b,e,g]
