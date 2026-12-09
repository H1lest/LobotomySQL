from typing import Any
from io import BytesIO
import random

a = random.choice([True, False])
r = lambda: random.choice([a, not a])
PRIMES = list(map(int, """998551	998561	998617	998623	998629	998633	998651	998653	998681	998687
998689	998717	998737	998743	998749	998759	998779	998813	998819	998831
998839	998843	998857	998861	998897	998909	998917	998927	998941	998947
998951	998957	998969	998983	998989	999007	999023	999029	999043	999049
999067	999083	999091	999101	999133	999149	999169	999181	999199	999217
999221	999233	999239	999269	999287	999307	999329	999331	999359	999371
999377	999389	999431	999433	999437	999451	999491	999499	999521	999529
999541	999553	999563	999599	999611	999613	999623	999631	999653	999667
999671	999683	999721	999727	999749	999763	999769	999773	999809	999853
999863	999883	999907	999917	999931	999953	999959	999961	999979	999983
1000003	1000033	1000037	1000039	1000081	1000099	1000117	1000121	1000133	1000151
1000159	1000171	1000183	1000187	1000193	1000199	1000211	1000213	1000231	1000249
1000253	1000273	1000289	1000291	1000303	1000313	1000333	1000357	1000367	1000381
1000393	1000397	1000403	1000409	1000423	1000427	1000429	1000453	1000457	1000507
1000537	1000541	1000547	1000577	1000579	1000589	1000609	1000619	1000621	1000639
1000651	1000667	1000669	1000679	1000691	1000697	1000721	1000723	1000763	1000777
1000793	1000829	1000847	1000849	1000859	1000861	1000889	1000907	1000919	1000921
1000931	1000969	1000973	1000981	1000999	1001003	1001017	1001023	1001027	1001041
1001069	1001081	1001087	1001089	1001093	1001107	1001123	1001153	1001159	1001173
1001177	1001191	1001197	1001219	1001237	1001267	1001279	1001291	1001303	1001311
1006633	1006637	1006651	1006711	1006721	1006739	1006751	1006769	1006781	1006783
1006799	1006847	1006853	1006861	1006877	1006879	1006883	1006891	1006897	1006933
1006937	1006949	1006969	1006979	1006987	1006991	1007021	1007023	1007047	1007059
1007081	1007089	1007099	1007117	1007119	1007129	1007137	1007161	1007173	1007179
1007203	1007231	1007243	1007249	1007297	1007299	1007309	1007317	1007339	1007353
1007359	1007381	1007387	1007401	1007417""".replace("\n", "\t").split("\t")))
FAST_PRIME_NUMBERS_DATA_DESERIALIZE_DICT = {0: range(1, 2), 1: range(3, 5), 2: range(6, 7), 3: range(8, 10), 4: range(11, 12), 5: range(13, 15), 6: range(16, 17), 7: range(18, 20), 8: range(21, 22), 9: range(23, 25), 10: range(26, 27), 11: range(28, 30), 12: range(31, 32), 13: range(33, 35), 14: range(36, 37), 15: range(38, 40), 16: range(40, 42), 17: range(43, 44), 18: range(45, 47), 19: range(48, 49), 20: range(50, 52), 21: range(53, 54), 22: range(55, 57), 23: range(58, 59), 24: range(60, 62), 25: range(63, 64), 26: range(65, 67), 27: range(68, 69), 28: range(70, 72), 29: range(73, 74), 30: range(75, 77), 31: range(78, 79), 32: range(80, 82), 33: range(83, 84), 34: range(85, 87), 35: range(88, 89), 36: range(90, 92), 37: range(93, 94), 38: range(95, 97), 39: range(98, 99), 40: range(100, 102), 41: range(103, 104), 42: range(105, 107), 43: range(108, 109), 44: range(110, 112), 45: range(113, 114), 46: range(115, 117), 47: range(118, 119), 48: range(120, 122), 49: range(123, 124), 50: range(125, 127), 51: range(128, 129), 52: range(130, 132), 53: range(133, 134), 54: range(135, 137), 55: range(138, 139), 56: range(140, 142), 57: range(143, 144), 58: range(145, 147), 59: range(148, 149), 60: range(150, 152), 61: range(153, 154), 62: range(155, 157), 63: range(158, 159), 64: range(160, 162), 65: range(163, 164), 66: range(165, 167), 67: range(168, 169), 68: range(170, 172), 69: range(173, 174), 70: range(175, 177), 71: range(178, 179), 72: range(180, 182), 73: range(182, 184), 74: range(185, 187), 75: range(187, 189), 76: range(190, 192), 77: range(192, 194), 78: range(195, 197), 79: range(197, 199), 80: range(200, 202), 81: range(202, 204), 82: range(205, 206), 83: range(207, 209), 84: range(210, 211), 85: range(212, 214), 86: range(215, 216), 87: range(217, 219), 88: range(220, 221), 89: range(222, 224), 90: range(225, 226), 91: range(227, 229), 92: range(230, 231), 93: range(232, 234), 94: range(235, 236), 95: range(237, 239), 96: range(240, 241), 97: range(242, 244), 98: range(245, 246), 99: range(247, 249), 100: range(250, 251), 101: range(252, 254), 102: range(255, 256), 103: range(257, 259), 104: range(260, 261), 105: range(262, 264), 106: range(265, 266), 107: range(267, 269), 108: range(270, 271), 109: range(272, 274), 110: range(275, 276), 111: range(277, 279), 112: range(280, 281), 113: range(282, 284), 114: range(285, 286), 115: range(287, 289), 116: range(290, 291), 117: range(292, 294), 118: range(295, 296), 119: range(297, 299), 120: range(300, 301), 121: range(302, 304), 122: range(305, 306), 123: range(307, 309), 124: range(310, 311), 125: range(312, 314), 126: range(315, 316), 127: range(317, 319), 128: range(320, 321), 129: range(322, 324), 130: range(325, 326), 131: range(327, 329), 132: range(329, 331), 133: range(332, 334), 134: range(334, 336), 135: range(337, 339), 136: range(339, 341), 137: range(342, 344), 138: range(344, 346), 139: range(347, 349), 140: range(349, 351), 141: range(352, 353), 142: range(354, 356), 143: range(357, 358), 144: range(359, 361), 145: range(362, 363), 146: range(364, 366), 147: range(367, 368), 148: range(369, 371), 149: range(372, 373), 150: range(374, 376), 151: range(377, 378), 152: range(379, 381), 153: range(382, 383), 154: range(384, 386), 155: range(387, 388), 156: range(389, 391), 157: range(392, 393), 158: range(394, 396), 159: range(397, 398), 160: range(399, 401), 161: range(402, 403), 162: range(404, 406), 163: range(407, 408), 164: range(409, 411), 165: range(412, 413), 166: range(414, 416), 167: range(417, 418), 168: range(419, 421), 169: range(422, 423), 170: range(424, 426), 171: range(427, 428), 172: range(429, 431), 173: range(432, 433), 174: range(434, 436), 175: range(437, 438), 176: range(439, 441), 177: range(442, 443), 178: range(444, 446), 179: range(447, 448), 180: range(449, 451), 181: range(452, 453), 182: range(454, 456), 183: range(457, 458), 184: range(459, 461), 185: range(462, 463), 186: range(464, 466), 187: range(467, 468), 188: range(469, 471), 189: range(472, 473), 190: range(474, 476), 191: range(476, 478), 192: range(479, 481), 193: range(481, 483), 194: range(484, 486), 195: range(486, 488), 196: range(489, 491), 197: range(491, 493), 198: range(494, 496), 199: range(496, 498), 200: range(499, 500), 201: range(501, 503), 202: range(504, 505), 203: range(506, 508), 204: range(509, 510), 205: range(511, 513), 206: range(514, 515), 207: range(516, 518), 208: range(519, 520), 209: range(521, 523), 210: range(524, 525), 211: range(526, 528), 212: range(529, 530), 213: range(531, 533), 214: range(534, 535), 215: range(536, 538), 216: range(539, 540), 217: range(541, 543), 218: range(544, 545), 219: range(546, 548), 220: range(549, 550), 221: range(551, 553), 222: range(554, 555), 223: range(556, 558), 224: range(559, 560), 225: range(561, 563), 226: range(564, 565), 227: range(566, 568), 228: range(569, 570), 229: range(571, 573), 230: range(574, 575), 231: range(576, 578), 232: range(579, 580), 233: range(581, 583), 234: range(584, 585), 235: range(586, 588), 236: range(589, 590), 237: range(591, 593), 238: range(594, 595), 239: range(596, 598), 240: range(599, 600), 241: range(601, 603), 242: range(604, 605), 243: range(606, 608), 244: range(609, 610), 245: range(611, 613), 246: range(614, 615), 247: range(616, 618), 248: range(619, 620), 249: range(621, 623), 250: range(624, 625), 251: range(626, 628), 252: range(629, 630), 253: range(631, 633), 254: range(634, 635), 255: range(636, 637)}


class PrimeNumbersData:
    def __init__(self, serialized_bytes: bytes | None = None, unserialized_bytes: bytes | None = None,
                 serialized_bytesio: BytesIO | None = None, make_head: bool = True, fast_mode: bool = False,
                 please_do_not_give_me_theese_fucking_useless_warns_i_really_dont_want_them_they_just_breaks_freakin_everything: bool = False):
        self._direct_readonly = False
        self._fast_mode = fast_mode
        self._serialized = not (serialized_bytes is None and serialized_bytesio is None)
        self._make_head = make_head
        self._version: int = 0
        c = 3

        if serialized_bytes is None: c -= 1
        if unserialized_bytes is None: c -= 1
        if serialized_bytesio is None: c -= 1

        if c != 1: raise ValueError("There must be one and only one argument")

        if not unserialized_bytes is None:
            self._direct_readonly = True
            self._payload = serialized_bytesio

        if unserialized_bytes is None and make_head and not please_do_not_give_me_theese_fucking_useless_warns_i_really_dont_want_them_they_just_breaks_freakin_everything:
            raise Warning("make_head is an argument for working with unserialized bytes. As it is unspecified, make_head will be ignored")

        if not serialized_bytes is None:
            self._payload: BytesIO | bytes = serialized_bytes
        elif not serialized_bytesio is None:
            self._payload: bytes | BytesIO = serialized_bytesio
        else:
            self._payload: BytesIO | bytes = unserialized_bytes

        if self._serialized:
            if type(self._payload) == bytes:
                self._read_bytes_head()
            else:
                self._read_bytesio_head()

    def _read_bytesio_head(self):
        if not self._payload.read(2) == (0).to_bytes(2):
            self._payload.seek(0)
            return

        self._version = int.from_bytes(self._payload.read(4))

    def _read_bytes_head(self):
        if not self._payload[0:2] == (0).to_bytes(2):
            return

        self._version = int.from_bytes(self._payload[2:7])

    @staticmethod
    def deserialize(data: bytes) -> bytes:
        if not type(data) == bytes: raise TypeError(f"bytes expected, but got {str(type(data))}")
        ret = b""

        pos = 0
        while True:
            l = int.from_bytes(data[pos:pos+2])
            pos += 2
            pl_int = int.from_bytes(data[pos:pos+l])
            pos += l
            value = 0

            if not pl_int == 1:
                for p in PRIMES:
                    if pl_int % p == 0: value += 1

            ret += value.to_bytes()
            if pos >= len(data): break

        return ret

    @staticmethod
    def serialize(data: bytes) -> bytes:
        if not type(data) == bytes: raise TypeError(f"bytes expected, but got {str(type(data))}")
        ret = b""
        int_payload_list = []

        for i in range(len(data)):
            tmp = data[i]
            int_payload = 1

            primes = PRIMES.copy()
            random.shuffle(primes)

            for _ in range(tmp):
                int_payload *= primes.pop()

            int_payload_list.append(int_payload)

        for _ in range(len(int_payload_list)):
            pl: int = int_payload_list.pop(0)
            byte_len = pl.bit_length() // 8 + 1
            ret += byte_len.to_bytes(2)
            ret += pl.to_bytes(byte_len)

        return ret

    @staticmethod
    def deserialize_fast(data: bytes) -> bytes:
        if not type(data) == bytes: raise TypeError(f"bytes expected, but got {str(type(data))}")
        ret = b""

        pos = 0
        while True:
            l = int.from_bytes(data[pos:pos + 2])
            pos += 2
            pos += l

            for k in FAST_PRIME_NUMBERS_DATA_DESERIALIZE_DICT.keys():
                if l in FAST_PRIME_NUMBERS_DATA_DESERIALIZE_DICT[k]: ret += k.to_bytes()

            if pos >= len(data): break

        return ret
