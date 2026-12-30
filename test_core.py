import pandas as pd
import pytest
from io import BytesIO
from salespulse.core import clean, excel_sheets, quality_report, read_dataset

def test_csv_quality():
    frame=read_dataset('sample.csv', b'item,amount\na,2\nb,\n')
    report=quality_report(frame)
    assert frame.shape==(2,2) and report.loc[1,'Missing']==1
    assert report.loc[1,'Completeness %']==50

def test_cleaning_returns_copies():
    original=pd.DataFrame({'value':[1.0,None,1.0]})
    assert len(clean(original,'drop_duplicates'))==2
    assert len(clean(original,'drop_missing'))==2
    assert clean(original,'fill_missing','value','mean')['value'].isna().sum()==0
    assert original['value'].isna().sum()==1

def test_validation_errors():
    for name,data in [('bad.txt',b'x'),('empty.csv',b'')]:
        with pytest.raises(ValueError): read_dataset(name,data)

def test_rename_and_conflicts():
    frame=pd.DataFrame({'old':[1],'taken':[2]})
    assert 'new' in clean(frame,'rename','old',value='new')
    with pytest.raises(ValueError): clean(frame,'rename','old',value='taken')

def test_excel_sheet_selection():
    book=BytesIO()
    with pd.ExcelWriter(book,engine='openpyxl') as writer:
        pd.DataFrame({'a':[1]}).to_excel(writer,sheet_name='First',index=False)
        pd.DataFrame({'b':[2]}).to_excel(writer,sheet_name='Second',index=False)
    assert excel_sheets(book.getvalue())==['First','Second']
    assert list(read_dataset('book.xlsx',book.getvalue(),sheet_name='Second').columns)==['b']
import pandas as pd
from salespulse.analytics import answer_question, business_metrics, discover_insights, recommend_chart

def test_question_parser_validated_numeric_and_quality():
    df=pd.DataFrame({'revenue':[10.0,20.0,None], 'group':['a','a','b']})
    assert '1 missing' in answer_question(df,'How many missing values?')
    assert '15' in answer_question(df,'average revenue')
    assert 'cannot answer' in answer_question(df,'execute arbitrary code')

def test_insights_have_evidence_and_method():
    df=pd.DataFrame({'x':[1,2,3,100,None], 'y':[2,4,6,200,8]})
    findings=discover_insights(df)
    assert findings and all(f['evidence'] and f['method'] for f in findings)

def test_business_metrics_keep_meanings_separate():
    metrics=business_metrics(pd.DataFrame({'Revenue':[5,7],'Profit':[2,3],'Cost':[1,2]}))
    assert metrics['revenue']['total']==12
    assert metrics['profit']['total']==5
    assert 'expense' not in metrics

def test_chart_recommendation():
    assert recommend_chart(pd.DataFrame({'x':[1,2]}))=='histogram'
    assert recommend_chart(pd.DataFrame({'x':[1,2],'g':['a','b']}))=='bar'
import pandas as pd
import pytest
from salespulse.analytics import compare_datasets, simulate_change

def test_dataset_comparison_counts_and_changes():
    old=pd.DataFrame({'id':[1,2],'v':[10,20]})
    new=pd.DataFrame({'id':[2,3],'v':[25,30]})
    result=compare_datasets(old,new,'id')
    assert result['counts']=={'new':1,'removed':1,'changed_cells':1}
    assert result['changed'].iloc[0]['before']==20

def test_dataset_comparison_rejects_ambiguous_keys():
    with pytest.raises(ValueError): compare_datasets(pd.DataFrame({'id':[1,1]}),pd.DataFrame({'id':[1]}),'id')

def test_scenario_is_labeled_and_validated():
    result=simulate_change(100,5)
    assert result['scenario']==105 and 'not a prediction' in result['label']
    with pytest.raises(ValueError): simulate_change(100,20000)
from salespulse.core import dataset_state_key

def test_dataset_state_key_tracks_content_and_sheet():
    assert dataset_state_key('same.csv',b'a\n1')==dataset_state_key('same.csv',b'a\n1')
    assert dataset_state_key('same.csv',b'a\n1')!=dataset_state_key('same.csv',b'a\n2')
    assert dataset_state_key('book.xlsx',b'bytes','A')!=dataset_state_key('book.xlsx',b'bytes','B')
from io import BytesIO
from salespulse.core import export_dataset

def test_exports_round_trip_without_mutating_source():
    source=pd.DataFrame({'name':['café'],'value':[2]})
    csv=export_dataset(source,'csv')
    assert pd.read_csv(BytesIO(csv)).iloc[0]['name']=='café'
    xlsx=export_dataset(source,'xlsx')
    assert pd.read_excel(BytesIO(xlsx)).equals(source)
    assert source.iloc[0]['value']==2

def test_export_rejects_unknown_format():
    with pytest.raises(ValueError): export_dataset(pd.DataFrame({'x':[1]}),'json')

def test_fill_rejects_non_numeric_empty_mean_and_blank_constant():
    with pytest.raises(ValueError): clean(pd.DataFrame({'x':['bad',None]}),'fill_missing','x','mean')
    with pytest.raises(ValueError): clean(pd.DataFrame({'x':[None,None]}),'fill_missing','x','median')
    with pytest.raises(ValueError): clean(pd.DataFrame({'x':[None]}),'fill_missing','x','constant','')
