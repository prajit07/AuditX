// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract EvidenceVerifier {
    struct EvidenceHash {
        string evidenceId;
        string sha256Hash;
        uint256 timestamp;
        string agentId;
    }

    mapping(string => EvidenceHash) public evidenceStore;
    event HashStored(string evidenceId, string sha256Hash, uint256 timestamp, string agentId);

    function storeHash(string memory _evidenceId, string memory _hash, string memory _agentId) public {
        evidenceStore[_evidenceId] = EvidenceHash({
            evidenceId: _evidenceId,
            sha256Hash: _hash,
            timestamp: block.timestamp,
            agentId: _agentId
        });
        emit HashStored(_evidenceId, _hash, block.timestamp, _agentId);
    }

    function verifyHash(string memory _evidenceId, string memory _hash) public view returns (bool) {
        return keccak256(bytes(evidenceStore[_evidenceId].sha256Hash)) == keccak256(bytes(_hash));
    }

    function getEvidence(string memory _evidenceId) public view returns (EvidenceHash memory) {
        return evidenceStore[_evidenceId];
    }
}
