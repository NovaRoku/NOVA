from nova_table import *
def test():
 g=Game('chess')
 assert len(g.moves)==20
 assert sum(len(list(legal(moved(START,i,j),False,g.rights,-1))) for i,j in g.moves)==400
 for i in (53,45,12,28,54,38,3,39):g.chess(i)
 assert g.done.startswith('Checkmate'),g.state()
 g=Game('chess')
 for i in (52,36,8,16,36,28,11,27,28,19):g.chess(i)
 assert g.b[27]==' ' and g.b[19]=='P'
 g=Game('chess')
 for i in (52,36,8,16,62,45,9,17,61,52,10,18,60,62):g.chess(i)
 assert g.b[61:63]=='RK'
 g=Game('chess');g.b='    k   P'+' '*51+'K   ';g.rights=set();g.compute()
 for i in (8,0,1):g.chess(i)
 assert g.b[0]=='R'
 g=Game('four')
 for i in (0,1,0,1,0,1,0):g.four(i)
 assert g.done=='Coral wins'
 g=Game('pairs')
 for i in sorted(range(16),key=lambda i:g.deck[i]):g.pairs(i)
 assert g.done=='Player 1 wins'
 print('PASS chess, castling, promotion, en passant, mate, four and pairs')
test()
