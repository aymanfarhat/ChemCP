from fastmcp import FastMCP
from rdkit import Chem, DataStructs
from rdkit.Chem import AllChem, Descriptors

mcp = FastMCP(
    name="Cheminformatics Assitsant MCP Server",
    instructions="This MCP server provides cheminformatics tools powered by RDKit"
)

@mcp.tool
def get_fingerprint(smiles: str) -> str:
    """Get the fingerprint of a given SMILES string molecule

    Args:
        smiles (str): SMILES string of the molecule

    Returns:
        str: Fingerprint
    """
    mol = Chem.MolFromSmiles(smiles)
    fp = AllChem.GetMorganFingerprintAsBitVect(mol, radius=2, nBits=2048)

    bitstring = fp.ToBitString()

    return bitstring

@mcp.tool
def get_tanimoto_similarity(smiles1: str, smiles2: str) -> float:
    """Get the similarity between two molecules using the Tanimoto similarity metric

    Args:
        smiles1 (str): SMILES string of the first molecule
        smiles2 (str): SMILES string of the second molecule

    Returns:
        float: Similarity
    """
    mol1 = Chem.MolFromSmiles(smiles1)
    mol2 = Chem.MolFromSmiles(smiles2)

    fp1 = AllChem.GetMorganFingerprintAsBitVect(mol1, radius=2, nBits=2048)
    fp2 = AllChem.GetMorganFingerprintAsBitVect(mol2, radius=2, nBits=2048)

    similarity = DataStructs.TanimotoSimilarity(fp1, fp2)

    return similarity

@mcp.tool
def get_similarity_matrix(smiles_list: list[str]) -> list[list[float]]:
    """Get the similarity matrix between a list of molecules

    Args:
        smiles_list (list[str]): List of SMILES strings of the molecules

    Returns:
        list[list[float]]: Similarity matrix
    """
    mol_list = [Chem.MolFromSmiles(smiles) for smiles in smiles_list]
    fp_list = [AllChem.GetMorganFingerprintAsBitVect(mol, radius=2, nBits=2048) for mol in mol_list]

    similarity_matrix = [[DataStructs.TanimotoSimilarity(fp1, fp2) for fp2 in fp_list] for fp1 in fp_list]

    return similarity_matrix

#TODO: How could one make this more flexible where the user (LLM)can specify the descriptors they want?
@mcp.tool
def get_molecular_properties(smiles: str) -> dict:
    """Get the properties of a given SMILES string molecule

    Args:
        smiles (str): SMILES string of the molecule

    Returns:
        dict: Molecular properties
    """
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return {"error": "Invalid SMILES string"}
    target_descriptors = ["ExactMolWt", "MolLogP", "TPSA", "NumHDonors", "NumHAcceptors"]
    properties = {}
    for descriptor in target_descriptors:
        properties[descriptor] = getattr(Descriptors, descriptor)(mol)

    return properties

@mcp.tool
def get_sdf(smiles: str) -> str:
    """Get the SDF string of a given SMILES string molecule

    Args:
        smiles (str): SMILES string of the molecule

    Returns:
        str: SDF string
    """
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return {"error": "Invalid SMILES string"}
    sdf_string = Chem.MolToMolBlock(mol)

    return sdf_string

if __name__ == "__main__":
    mcp.run()