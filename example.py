def stats(values):
    present = [v for v in values if v is not None]
    return len(values), len(present), sum(present)/len(present) if present else None


if __name__ == "__main__":
    assert stats([0,None,8]) == (3,2,4)
    assert stats([None]) == (1,0,None)
    assert stats([]) == (0,0,None)
    print("All examples passed")
