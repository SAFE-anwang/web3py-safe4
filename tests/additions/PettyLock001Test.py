import pytest
from web3 import Web3, HTTPProvider

from safe4.client import Safe4


@pytest.fixture
def safe4():
    w3 = Web3(HTTPProvider("http://10.0.0.197:40405"))
    return Safe4(w3)


def test_batchDeposit4One(safe4):
    privateKey: str = "0x74ea361f10374c2f372943bfbe0c26a6928ec4ba2cfecfb2822828c49ac78cfe"
    txid = safe4.pettylock001.batchDeposit4One(privateKey, 10 ** 18, "0xf982e98c035f3240aE0d173098203A26C8A15d1D", 20, 1,
                                              0)
    print(txid)


def test_withdrawByID(safe4):
    privateKey: str = "0x74ea361f10374c2f372943bfbe0c26a6928ec4ba2cfecfb2822828c49ac78cfe"
    ids = safe4.pettylock001.getAvailableIDs("0xf982e98c035f3240aE0d173098203A26C8A15d1D", 0, 100)
    txid = safe4.pettylock001.withdrawByID(privateKey, ids)
    print(txid)


def test_getTotalAmount(safe4):
    info = safe4.pettylock001.getTotalAmount("0xf982e98c035f3240aE0d173098203A26C8A15d1D")
    print(info)


def test_getTotalIDs(safe4):
    ids = safe4.pettylock001.getTotalIDs("0xf982e98c035f3240aE0d173098203A26C8A15d1D", 0, 100)
    print(ids)


def test_getAvailableAmount(safe4):
    info = safe4.pettylock001.getAvailableAmount("0xf982e98c035f3240aE0d173098203A26C8A15d1D")
    print(info)


def test_getAvailableIDs(safe4):
    ids = safe4.pettylock001.getAvailableIDs("0xf982e98c035f3240aE0d173098203A26C8A15d1D", 0, 100)
    print(ids)


def test_getLockedAmount(safe4):
    info = safe4.pettylock001.getLockedAmount("0xf982e98c035f3240aE0d173098203A26C8A15d1D")
    print(info)


def test_getLockedIDs(safe4):
    ids = safe4.pettylock001.getLockedIDs("0xf982e98c035f3240aE0d173098203A26C8A15d1D", 0, 100)
    print(ids)


def test_getRecordByID(safe4):
    record = safe4.pettylock001.getRecordByID(1180)
    print(record)
